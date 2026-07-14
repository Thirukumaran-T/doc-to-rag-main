# app/models/corpus.py
from pydantic import BaseModel
from typing import Optional

class CorpusCreate(BaseModel):
    name: str
    description: Optional[str] = None

class CorpusResponse(BaseModel):
    id: str
    name: str
    description: Optional[str] = None

class CorpusRename(BaseModel):
    name: str
