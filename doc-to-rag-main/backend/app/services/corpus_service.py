# app/services/corpus_service.py
from app.db.mongo import corpus_col
from bson import ObjectId
from datetime import datetime

def create_corpus(data: dict):
    corpus = {
        "name": data["name"],
        "description": data.get("description"),
        "createdAt": datetime.utcnow()
    }
    result = corpus_col.insert_one(corpus)
    corpus["_id"] = result.inserted_id
    return corpus

def get_all_corpuses():
    corpuses = []
    for c in corpus_col.find():
        corpuses.append({
            "id": str(c["_id"]),
            "name": c["name"],
            "description": c.get("description")
        })
    return corpuses

def get_corpus_by_id(corpus_id: str):
    corpus = corpus_col.find_one({"_id": ObjectId(corpus_id)})
    if not corpus:
        return None
    return {
        "id": str(corpus["_id"]),
        "name": corpus["name"],
        "description": corpus.get("description")
    }
