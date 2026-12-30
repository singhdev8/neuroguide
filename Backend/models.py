"""Matches free text to the emotions and symptoms in the graph."""
import logging
import re

from sentence_transformers import SentenceTransformer, util

from database import get_session

log = logging.getLogger(__name__)

# At least one concept must reach STRONG_MATCH. Weaker ones are then included too.
STRONG_MATCH = 0.33
WEAK_MATCH = 0.25

# Loaded on the first request, because loading at startup exceeded the host's time limit.
_model = None
_concepts = []
_aliases = {}
_embeddings = None


def reload_concepts():
    """Read the concepts and saved phrases from the graph."""
    global _model, _concepts, _aliases, _embeddings
    try:
        with get_session() as session:
            records = list(session.run("""
                MATCH (n)
                WHERE n:Emotion OR n:Symptom
                RETURN DISTINCT n.name AS name, coalesce(n.aliases, []) AS aliases
            """))
    except Exception:
        log.exception("Could not load concepts from the graph")
        return

    _concepts = [r["name"] for r in records]
    _aliases = {alias.lower(): r["name"] for r in records for alias in r["aliases"]}
    if _concepts:
        if _model is None:
            _model = SentenceTransformer("all-mpnet-base-v2")
        _embeddings = _model.encode(_concepts, convert_to_tensor=True)


def extract_emotions(text):
    if not _concepts:
        reload_concepts()
    if not _concepts:
        return []

    lowered = text.lower()
    for alias, concept in _aliases.items():
        if re.search(rf"(?<!\w){re.escape(alias)}(?!\w)", lowered):
            return [concept]

    scores = util.cos_sim(_model.encode(text, convert_to_tensor=True), _embeddings)[0].tolist()
    if max(scores) <= STRONG_MATCH:
        return []
    return [concept for concept, score in zip(_concepts, scores) if score > WEAK_MATCH]
