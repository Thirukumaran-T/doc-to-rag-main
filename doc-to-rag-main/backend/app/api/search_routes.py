# app/api/search_routes.py
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.services.search_service import search_context

router = APIRouter(prefix="/api/search", tags=["Search"])

class SearchRequest(BaseModel):
    corpusId: str
    question: str

@router.post("/")
def search(req: SearchRequest):
    if not req.corpusId:
        raise HTTPException(status_code=400, detail="corpusId required")

    result = search_context(
        question=req.question,
        corpus_id=req.corpusId
    )

    return result
