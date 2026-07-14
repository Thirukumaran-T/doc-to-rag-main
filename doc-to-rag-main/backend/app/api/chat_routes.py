# app/api/chat_routes.py
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.services.chat_service import chat_with_corpus

router = APIRouter(prefix="/api/chat", tags=["Chat"])

class ChatRequest(BaseModel):
    corpusId: str
    question: str

@router.post("/")
def chat(req: ChatRequest):
    if not req.corpusId:
        raise HTTPException(status_code=400, detail="corpusId required")

    return chat_with_corpus(
        question=req.question,
        corpus_id=req.corpusId
    )
