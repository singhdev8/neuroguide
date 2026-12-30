import logging
from collections import Counter

import httpx
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

import fallback
from explanation import generate_explanation
from kg_engine import count_graph
from models import extract_emotions
from recommender import recommend
from safety import crisis_payload, is_crisis
from user_memory import get_user_history, save_feedback

log = logging.getLogger(__name__)
router = APIRouter()

# Used when a caller sends no id. The web page sends a random id per browser.
DEFAULT_USER = "guest"


class Messages(BaseModel):
    texts: list[str]
    user_id: str = DEFAULT_USER


class Query(BaseModel):
    query: str


class Feedback(BaseModel):
    technique: str
    liked: bool
    user_id: str = DEFAULT_USER


@router.post("/recommend")
def get_recommendation(data: Messages):
    # Support contacts come before any wellness technique.
    if any(is_crisis(text) for text in data.texts):
        return {"recommendations": [], "fallback": False, **crisis_payload()}

    inputs = sorted({concept for text in data.texts for concept in extract_emotions(text)})
    techniques = recommend(inputs, data.user_id) if inputs else []
    if not techniques:
        return {"recommendations": [], "fallback": True, "query": " ".join(data.texts)}

    return {
        "recommendations": [
            {
                "technique": t["name"],
                "score": round(t["score"], 1),
                "explanation": generate_explanation(inputs, t["name"]),
            }
            for t in techniques
        ],
        "fallback": False,
    }


@router.post("/ai-fallback")
def ai_fallback(data: Query):
    # A crisis message is never sent to the language model or saved to the graph.
    if is_crisis(data.query):
        return {"answer": "", "source": "safety", **crisis_payload()}
    try:
        return fallback.answer(data.query)
    except (httpx.HTTPError, KeyError, ValueError):
        log.exception("Language model request failed")
        raise HTTPException(502, "The language model is not available right now.")


@router.post("/feedback")
def feedback(data: Feedback):
    save_feedback(data.user_id, data.technique, data.liked)
    return {"message": "feedback saved"}


@router.get("/analytics")
def analytics(user_id: str = DEFAULT_USER):
    liked, disliked = split_history(user_id)
    return {
        "liked": [{"technique": k, "count": v} for k, v in Counter(liked).items()],
        "disliked": [{"technique": k, "count": v} for k, v in Counter(disliked).items()],
        "total_liked": len(liked),
        "total_disliked": len(disliked),
    }


@router.get("/insights")
def get_insights(user_id: str = DEFAULT_USER):
    liked, disliked = split_history(user_id)
    if not liked and not disliked:
        return {"insights": ["No feedback yet."]}

    insights = [f"{len(liked)} of {len(liked) + len(disliked)} suggestions were marked helpful."]
    if liked:
        insights.append(f"Most often marked helpful: {Counter(liked).most_common(1)[0][0]}.")
    if disliked:
        insights.append(f"Most often marked not helpful: {Counter(disliked).most_common(1)[0][0]}.")
    if {"Meditation", "Breathing Exercise", "Mindfulness"} & set(liked):
        insights.append("Calming techniques have been marked helpful.")
    if {"Walking", "Exercise", "Yoga"} & set(liked):
        insights.append("Physical activity has been marked helpful.")
    return {"insights": insights}


@router.get("/graph-stats")
def graph_stats():
    nodes, relationships = count_graph()
    return {"nodes": nodes, "relationships": relationships, "hop_depth": 3}


def split_history(user_id):
    history = get_user_history(user_id)
    liked = [h["technique"] for h in history if h["liked"]]
    disliked = [h["technique"] for h in history if not h["liked"]]
    return liked, disliked
