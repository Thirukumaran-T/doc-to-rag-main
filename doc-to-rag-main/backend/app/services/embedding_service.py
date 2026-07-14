# app/services/embedding_service.py
from app.db.mongo import embed_col, doc_col
from app.rag.embedder import generate_embedding
from datetime import datetime

def save_embeddings(chunks, corpus_id: str):
    records = []

    for chunk in chunks:
        vector = generate_embedding(chunk.page_content)

        records.append({
            "corpusId": str(corpus_id),
            "chunkText": chunk.page_content,
            "embedding": vector,
            "createdAt": datetime.utcnow()
        })

    if records:
        embed_col.insert_many(records)

    return len(records)