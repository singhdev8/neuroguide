# NeuroGuide

NeuroGuide is a conversational recommender for everyday mental wellness. A user describes how they feel, and the system follows links in a Neo4j knowledge graph to suggest techniques such as breathing exercises, journaling or a sleep routine. If the graph has no match, a language model answers, and its suggestions are added to the graph.

> **Not medical advice.** NeuroGuide is a student project. It does not diagnose or treat any condition. If you or someone else may be in danger, contact your local emergency services. In India, call 112, or 14416 for the free Tele-MANAS mental health helpline. For other countries, see [Find A Helpline](https://findahelpline.com).

## How it works

```mermaid
flowchart TD
    A[User describes how they feel] --> S{Signs of a crisis?}
    S -->|Yes| T[Show support contacts]
    S -->|No| B{Match to an emotion or symptom}
    B -->|Match found| C[Follow paths in the graph]
    C --> D[Score and rank techniques]
    D --> E[Show suggestions]
    E --> F[User marks Helpful or Not for me]
    F --> D
    B -->|No match| G[Ask the language model]
    G --> H[Show the answer]
    G --> I[Add techniques to the graph]
```

1. **Safety check.** A phrase check looks for signs of suicide, self-harm or overdose. If it finds any, the user sees support contacts instead of techniques, and the message is not sent to the language model or saved to the graph. If a message reaches the language model in step 5, the model is also told to flag danger.
2. **Matching.** The text is first checked against saved phrases (aliases). If none match, it is compared with every emotion and symptom in the graph using sentence embeddings (`all-mpnet-base-v2`) and cosine similarity.
3. **Graph search.** The system looks for techniques along three kinds of path. Shorter paths score higher.

   | Path | Hops | Points |
   |---|---|---|
   | Emotion or symptom → technique | 1 | 3 |
   | Emotion → symptom → technique | 2 | 2 |
   | Emotion → symptom → behaviour → technique | 3 | 1 |

   A technique reached by more than one kind of path collects points from each.
4. **Feedback.** Each technique's score is adjusted by its average past feedback, between -1 and +1.
5. **Fallback.** When nothing matches, Llama 3.3 70B (through the Groq API) suggests techniques. These are saved to the graph with the user's phrase as an alias, so the graph can answer a similar message next time.

### Example

"Anxiety" reaches Breathing Exercise directly (3 points) and again through Panic (2 points), so it scores 5. Sleep Routine and Meditation are reached through Insomnia and score 2 each.

## The knowledge graph

The seed file, [`data/kg_seed.cypher`](data/kg_seed.cypher), creates 45 relationships and these concepts:

| Type | Concepts | Examples |
|---|---|---|
| Technique | 20 | Journaling, Mindfulness |
| Symptom | 12 | Insomnia, Low Focus |
| Emotion | 10 | Anxiety, Burnout |
| Benefit | 10 | Calm Mind, Better Sleep |
| Behaviour | 6 | Procrastination, Doomscrolling |
| Lifestyle | 4 | Self Care, Work-Life Balance |

That is 62 distinct concepts. The file creates 63 nodes, because Restlessness appears twice. The graph grows as the fallback adds to it.

## Tech stack

- **API:** Python, FastAPI
- **Knowledge graph:** Neo4j
- **Feedback storage:** MongoDB
- **Text matching:** Sentence Transformers
- **Language model:** Llama 3.3 70B through the Groq API
- **Front end:** HTML, CSS, JavaScript, Chart.js

## Run it locally

You need Python 3.10 to 3.12, a Neo4j database, a MongoDB database and a Groq API key.

1. **Get the code and install the packages.**

   ```bash
   git clone https://github.com/singhdev8/neuroguide.git
   cd neuroguide/Backend
   python -m venv venv
   source venv/bin/activate        # Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. **Create `Backend/.env`** with your own values. Never commit this file.

   ```
   NEO4J_URI=
   NEO4J_USERNAME=
   NEO4J_PASSWORD=
   MONGO_URI=
   GROQ_API_KEY=
   ```

3. **Load the graph.** Paste the contents of `data/kg_seed.cypher` into Neo4j Browser and run it once. Running it again creates duplicates.

4. **Start the API** from the `Backend` folder.

   ```bash
   uvicorn app:app --reload --port 8000
   ```

5. **Start the front end.** In `FrontendC/index.html` and `FrontendC/dashboard.html`, set `API_BASE` to `http://localhost:8000`. Then, in a second terminal:

   ```bash
   cd neuroguide/FrontendC
   python -m http.server 5500
   ```

   Open http://localhost:5500. The first message is slow because the embedding model has to download and load.

## Test the crisis check

This needs no database or API key:

```bash
cd neuroguide/Backend
python -m unittest test_safety
```

## API

| Method | Endpoint | What it does |
|---|---|---|
| GET | `/` | Confirms the API is running |
| POST | `/recommend` | Returns ranked techniques, or support contacts, for `{"texts": ["I feel anxious"]}` |
| POST | `/ai-fallback` | Asks the language model, for `{"query": "..."}` |
| POST | `/feedback` | Saves feedback, for `{"user_id": "user1", "technique": "Journaling", "liked": true}` |
| GET | `/analytics` | Totals of liked and disliked techniques |
| GET | `/insights` | Short text summary of the feedback |
| GET | `/graph-stats` | Current number of nodes and relationships |

## Project structure

```
Backend/
  app.py           API entry point
  routes.py        Endpoints and language model fallback
  models.py        Matches text to emotions and symptoms
  safety.py        Crisis check and support contacts
  test_safety.py   Tests for the crisis check
  kg_engine.py     Graph search, and saving new techniques
  recommender.py   Scoring and ranking
  explanation.py   Text shown with each suggestion
  user_memory.py   Feedback storage
  database.py      Neo4j connection
FrontendC/
  index.html       Chat page
  dashboard.html   Analytics page
data/
  kg_seed.cypher   Starting graph
```

## Known limitations

- **Explanations are generic.** Every suggestion comes with the same sentence. The user does not see the path that led to it.
- **Feedback measures liking, not benefit.** The system does not know whether a technique was tried or helped.
- **There is one shared user.** The front end sends all feedback as `user1`, so suggestions are not yet personal to each user.
- **New links are not reviewed.** Techniques from the language model enter the graph without a human check.
- **The crisis check is basic.** It matches phrases in English and a few in Hindi, so it will miss some messages and flag some harmless ones. The language model's extra check only runs when the graph has no match. A clinician has not reviewed it.

## Next steps

- Show the graph path behind each suggestion, and test whether it helps users decide when to trust it.
- Review language model suggestions before they enter the graph.
- Have a mental health professional review the crisis check and its wording.
- Add separate user accounts.

## Author

Devkaran Singh Sarkaria, BTech in Computer Science and Engineering, Punjab Engineering College, Chandigarh
