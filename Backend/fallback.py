"""Language model answer for messages that match nothing in the graph."""
import os
import re
from string import capwords

import httpx

from kg_engine import add_alias, save_techniques
from models import reload_concepts
from safety import crisis_payload

GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"
# Groq retires models from time to time. Set GROQ_MODEL to change it without editing code.
MODEL = os.getenv("GROQ_MODEL") or "openai/gpt-oss-120b"

OFF_TOPIC_REPLY = ("I can only help with mental health and wellness topics. "
                   "Please describe how you are feeling emotionally or physically.")

# Clearly unrelated requests are answered without calling the model, which
# also checks the topic itself. Whole words only.
OFF_TOPIC = re.compile(
    r"\b(movies?|films?|netflix|anime|recipes?|coding|programming|cricket|football)\b",
    re.IGNORECASE,
)

SYSTEM_PROMPT = """You are a mental wellness assistant for an app called NeuroGuide.
First check if the user's message is related to mental health, emotions, physical symptoms, or wellbeing.

If NOT related to mental health (e.g. movie suggestions, coding, recipes etc):
Respond with exactly:
SYMPTOM: Unrelated
Sorry, I can only help with mental health and wellness related topics. Please describe how you are feeling emotionally or physically.

If the message suggests suicide, self-harm, an overdose, abuse or any immediate danger:
Respond with exactly:
SYMPTOM: Crisis

If YES related to mental health and there is no such danger:
First line MUST be: SYMPTOM: <one short keyword only e.g. Dizziness, Loneliness, Grief>
The keyword must be a single word or two words max.
Then suggest 2-3 practical evidence-based wellness techniques in this format:
1. Technique Name: description
2. Technique Name: description
3. Technique Name: description
IMPORTANT: Technique names must have spaces between words. Never use CamelCase.
Be concise and compassionate."""


def ask_model(query):
    response = httpx.post(
        GROQ_URL,
        headers={"Authorization": f"Bearer {os.getenv('GROQ_API_KEY')}"},
        json={
            "model": MODEL,
            "messages": [
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": query},
            ],
            "max_completion_tokens": 1500,
            "reasoning_effort": "low",
            "include_reasoning": False,
        },
        timeout=30.0,
    )
    response.raise_for_status()
    reply = response.json()["choices"][0]["message"]["content"]
    if not reply:
        raise ValueError("The language model returned an empty reply")
    return reply


def parse_reply(reply):
    """Split a reply into its symptom keyword (or None) and the text to show."""
    symptom, lines = None, []
    for line in filter(None, map(str.strip, reply.splitlines())):
        label = line.replace("*", "")
        if label.startswith("SYMPTOM:"):
            symptom = capwords(label.removeprefix("SYMPTOM:")) or None
        else:
            lines.append(line)
    return symptom, "\n".join(lines)


def technique_names(text):
    """Names from numbered lines such as "1. **Box Breathing**: breathe in...\""""
    names = []
    for line in text.splitlines():
        match = re.match(r"\d+[.)]\s*(.+?)(?::| [–—-] )", line)
        if not match:
            continue
        name = re.sub(r"(?<=[a-z])(?=[A-Z])", " ", match[1].strip("* "))
        name = capwords(name)
        if 4 < len(name) < 40 and len(name.split()) <= 5 and name not in names:
            names.append(name)
    return names


def answer(query):
    if OFF_TOPIC.search(query):
        return {"answer": OFF_TOPIC_REPLY, "source": "ai"}

    symptom, text = parse_reply(ask_model(query))

    # The model noticed a risk that the phrase check missed.
    if symptom and symptom.startswith("Crisis"):
        return {"answer": "", "source": "safety", **crisis_payload()}

    if symptom and symptom != "Unrelated" and len(symptom) >= 3:
        names = technique_names(text)
        if names:
            save_techniques(symptom, names)
            add_alias(symptom, query)
            reload_concepts()
    return {"answer": text, "source": "ai"}
