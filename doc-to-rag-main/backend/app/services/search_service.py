# app/services/search_service.py
from app.rag.retriever import retrieve_chunks

def search_context(question: str, corpus_id: str):
    chunks = retrieve_chunks(
        question = question.lower().strip(),
        corpus_id=corpus_id,
        k=5
    )

    context = "\n\n".join(
        [chunk["chunkText"] for chunk in chunks]
    )

    return {
        "context": context,
        "sources": chunks
    }
