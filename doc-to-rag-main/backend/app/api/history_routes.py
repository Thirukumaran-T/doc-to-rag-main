# app/api/history_routes.py
from fastapi import APIRouter
from app.services.chat_history_service import get_chat_history

router = APIRouter(prefix="/api/history", tags=["History"])

USER_ID = "demo-user"

@router.get("/{corpus_id}")
def load_history(corpus_id: str):
    messages = get_chat_history(USER_ID, corpus_id)
    return messages
