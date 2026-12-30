# NeuroGuide

A wellness recommender built on a knowledge graph. You write how you feel, and it suggests things to try, such as breathing exercises, journaling or a sleep routine.

**[Try it in your browser](https://quiet-bubblegum-f0f176.netlify.app)**

![NeuroGuide suggesting techniques for anxiety](docs/screenshot.png)

> This is a student project, not medical advice. If you are in danger, call your local emergency number. In India, call 112, or 14416 (Tele-MANAS) for free mental health support. For other countries, see [findahelpline.com](https://findahelpline.com).

## How it works

1. Your message is checked for signs of a crisis. If there are any, you see helpline numbers and nothing else happens with the message.
2. The text is matched to emotions and symptoms in the graph, first against saved phrases and then with sentence embeddings.
3. Neo4j looks for techniques linked to those concepts. Closer links score higher:

   | Path | Points |
   |---|---|
   | Emotion or symptom → technique | 3 |
   | Emotion → symptom → technique | 2 |
   | Emotion → symptom → behaviour → technique | 1 |

4. Past "Helpful" and "Not for me" clicks move a technique up or down by at most one point.
5. If nothing matches, a language model (GPT-OSS 120B on Groq) answers. Its techniques are saved to the graph, along with your phrase, so the graph can answer next time.

For example, Anxiety links straight to Breathing Exercise (3 points) and also reaches it through Panic (2 points), so it scores 5.

The starting graph in `data/kg_seed.cypher` has 62 nodes and 45 relationships.

## When the server is offline

The web page can also run without the server. It then follows the same graph paths and scoring in the browser, but matches keywords instead of using embeddings, and has no language model. A note on the page says so, and feedback stays in your browser.

## Running it

You need Python 3.10 to 3.12, a Neo4j database, a MongoDB database and a [Groq](https://console.groq.com) API key.

```bash
git clone https://github.com/singhdev8/neuroguide.git
cd neuroguide/Backend
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and fill in your own values.

Run `data/kg_seed.cypher` once in an empty Neo4j database, then start the API:

```bash
uvicorn app:app --reload
```

In a second terminal, serve the web pages:

```bash
cd neuroguide/FrontendC
python -m http.server 5500
```

Open http://localhost:5500. The first message is slow because the embedding model has to load.

The tests need no database: run `python -m unittest` in `Backend/`.

## Code

| File | What it does |
|---|---|
| `Backend/routes.py` | API endpoints |
| `Backend/safety.py` | Crisis check and helplines |
| `Backend/models.py` | Matches text to the graph |
| `Backend/kg_engine.py` | Graph queries |
| `Backend/recommender.py` | Ranking |
| `Backend/fallback.py` | Language model answers |
| `Backend/user_memory.py` | Feedback storage |
| `FrontendC/` | Chat page and analytics page. The API address is in `config.js`. |
| `FrontendC/offline.js` | Browser version for when the server is offline |
| `data/build_offline.py` | Updates the browser version after a change to the graph or the crisis check |

## What it can't do yet

- The explanation is the same general sentence every time. It doesn't show the path through the graph.
- It knows whether you marked a technique helpful, not whether you tried it or whether it worked.
- Nobody reviews the techniques that the language model adds. They are marked `added_by` in the graph, so they can be found and checked.
- There are no accounts. Feedback is tied to a random id in your browser, so it doesn't follow you to another device.
- The crisis check looks for phrases in English and some Hindi. It will miss some messages, and no clinician has reviewed it.

---

Devkaran Singh Sarkaria, Punjab Engineering College, Chandigarh
