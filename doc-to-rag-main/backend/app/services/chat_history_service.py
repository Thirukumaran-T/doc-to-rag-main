# app/services/chat_history_service.py
from app.db.mongo import chat_col
from bson import ObjectId
from datetime import datetime

def get_chat_history(user_id: str, corpus_id: str):
    record = chat_col.find_one({
        "userId": user_id,
        "corpusId": ObjectId(corpus_id)
    })

    return record["messages"] if record else []

def save_message(user_id: str, corpus_id: str, role: str, text: str):
    chat_col.update_one(
        {
            "userId": user_id,
            "corpusId": ObjectId(corpus_id)
        },
        {
            "$push": {
                "messages": {
                    "role": role,
                    "text": text,
                    "createdAt": datetime.utcnow()
                }
            },
            "$set": {
                "updatedAt": datetime.utcnow()
            }
        },
        upsert=True
    )
