# app/api/corpus_routes.py
from fastapi import APIRouter, HTTPException
from app.models.corpus import CorpusCreate
from app.services.corpus_service import (
    create_corpus,
    get_all_corpuses,
    get_corpus_by_id
)
from app.db.mongo import corpus_col, embed_col, chat_col
from bson import ObjectId
from app.models.corpus import CorpusRename

router = APIRouter(prefix="/api/corpus", tags=["Corpus"])

@router.post("/")
def create(data: CorpusCreate):
    corpus = create_corpus(data.dict())
    return {
        "id": str(corpus["_id"]),
        "name": corpus["name"],
        "description": corpus.get("description")
    }

@router.get("/")
def list_all():
    return get_all_corpuses()

@router.get("/{corpus_id}")
def get_one(corpus_id: str):
    corpus = get_corpus_by_id(corpus_id)
    if not corpus:
        raise HTTPException(status_code=404, detail="Corpus not found")
    return corpus

@router.put("/{corpus_id}")
def rename_corpus(corpus_id: str, data: CorpusRename):
    corpus_col.update_one(
        {"_id": ObjectId(corpus_id)},
        {"$set": {"name": data.name}}
    )
    return {"status": "ok"}

@router.delete("/{corpus_id}")
def delete_corpus(corpus_id: str):
    corpus_col.delete_one({"_id": ObjectId(corpus_id)})
    embed_col.delete_many({"corpusId": corpus_id})
    chat_col.delete_many({"corpusId": ObjectId(corpus_id)})
    return {"status": "deleted"}
