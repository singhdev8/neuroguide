import os

from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv()

_collection = None


def get_collection():
    global _collection
    if _collection is None:
        client = MongoClient(os.getenv("MONGO_URI"), serverSelectionTimeoutMS=5000)
        _collection = client["neuroguide"]["user_data"]
    return _collection


def save_feedback(user_id, technique, liked):
    get_collection().update_one(
        {"user_id": user_id},
        {"$push": {"history": {"technique": technique, "liked": liked}}},
        upsert=True,
    )


def get_user_history(user_id):
    user = get_collection().find_one({"user_id": user_id})
    return user.get("history", []) if user else []
