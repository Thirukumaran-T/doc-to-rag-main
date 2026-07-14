# app/rag/retriever.py
from app.db.mongo import embed_col
from app.rag.embedder import generate_embedding
from bson import ObjectId

def retrieve_chunks(question: str, corpus_id: str, k: int = 5):
    query_vector = generate_embedding(question)

    pipeline = [
        {
            "$vectorSearch": {
                "index": "embeddings_vector_index",
                "path": "embedding",
                "queryVector": query_vector,
                "numCandidates": 100,
                "limit": k,
                "filter": {
                    "corpusId": str(corpus_id)
                }
            }
        },
        {
            "$project": {
                "_id": 0,
                "chunkText": 1,
                "score": {"$meta": "vectorSearchScore"}
            }
        }
    ]

    results = list(embed_col.aggregate(pipeline))
    return results
