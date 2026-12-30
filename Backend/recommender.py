import logging
from collections import defaultdict

from pymongo.errors import PyMongoError

from kg_engine import get_techniques
from user_memory import get_user_history

log = logging.getLogger(__name__)


def recommend(inputs, user_id):
    """Rank techniques by graph score plus average past feedback (-1 to +1)."""
    try:
        history = get_user_history(user_id)
    except PyMongoError:
        # Suggestions still work without past feedback.
        log.exception("Could not read feedback")
        history = []

    votes = defaultdict(list)
    for entry in history:
        votes[entry["technique"]].append(1 if entry["liked"] else -1)

    techniques = get_techniques(inputs)
    for technique in techniques:
        past = votes.get(technique["name"])
        if past:
            technique["score"] += sum(past) / len(past)
    return sorted(techniques, key=lambda t: t["score"], reverse=True)
