"""Crisis check that runs before any recommendation or language model call.

This is a simple phrase check. It is meant to show support contacts too often
rather than too rarely, and it will still miss some messages. It is not a
clinical screening tool.
"""
import re

CRISIS_MESSAGE = (
    "It sounds like you may be going through something very painful, and I'm "
    "glad you said it. I'm a simple app and can't give you the help you "
    "deserve right now, but a real person can. Please contact one of these now. "
    "If you can, ask someone you trust to stay with you."
)

HELPLINES = [
    {
        "name": "Emergency services (India)",
        "contact": "112",
        "link": "tel:112",
        "note": "If you are in immediate danger or already hurt. "
                "Outside India, call your local emergency number.",
    },
    {
        "name": "Tele-MANAS (India)",
        "contact": "14416",
        "link": "tel:14416",
        "note": "Free government mental health helpline, open 24 hours a day.",
    },
    {
        "name": "Find A Helpline (other countries)",
        "contact": "findahelpline.com",
        "link": "https://findahelpline.com",
        "note": "Helplines listed by country.",
    },
]

_PATTERNS = [
    # English
    r"\bsuicid",
    r"\bkill(?:ing)? (?:my ?self|me)\b(?! with)",
    r"\b(?:end|ending|take|taking) my (?:own )?life\b",
    r"\bend(?:ing)? it all\b",
    r"\b(?:want|wanna|going|ready|wish i could|rather) (?:to )?(?:die|be dead)\b(?! of)",
    r"\bwish i (?:was|were) (?:dead|never born)\b",
    r"\b(?:do not|dont|no longer) (?:want to|wanna) (?:live|be alive|exist|wake up|be here)\b",
    r"\b(?:no reason|nothing) (?:left )?to live\b",
    r"\bbetter off (?:dead|without me)\b",
    r"\bcan(?:not|t| not) go on (?:living|anymore|any more|like this)\b",
    r"\b(?:hurt|hurting|harm|harming|cut|cutting) my ?self\b",
    r"\bself[ -]?harm",
    r"\boverdos",
    # Hindi in Latin letters
    r"\bkhud ?k(?:u|oo)shi\b",
    r"\b(?:mar|marna|mar jana) ch(?:a|aa)ht[aei]\b",
    r"\bmujhe mar(?:na|jana) h(?:ai|e)\b",
    r"\bje?ena nah?i+n? ch(?:a|aa)ht[aei]\b",
    r"\bjeene ka mann? nah?i+",
    # Hindi
    r"आत्महत्या",
    r"मरना चाहत",
    r"जीना नहीं चाहत",
]
_CRISIS_RE = re.compile("|".join(_PATTERNS), re.IGNORECASE)


def _normalise(text):
    text = re.sub(r"['’‘`]", "", str(text))
    return re.sub(r"\s+", " ", text).strip()


def is_crisis(text):
    """Return True if the text suggests that someone may be at risk."""
    return bool(_CRISIS_RE.search(_normalise(text)))


def crisis_payload():
    return {"crisis": True, "message": CRISIS_MESSAGE, "helplines": HELPLINES}
