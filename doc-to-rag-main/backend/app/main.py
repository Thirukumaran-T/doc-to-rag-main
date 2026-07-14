# app/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.db.mongo import corpus_col
from app.api.corpus_routes import router as corpus_router
from app.api.upload_routes import router as upload_router
from app.api.search_routes import router as search_router
from app.api.chat_routes import router as chat_router
from app.db.mongo import db
from app.db.mongo import client
from app.api.history_routes import router as history_router

app = FastAPI(title="Multi_Corpus RAG")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(corpus_router)
app.include_router(upload_router)
app.include_router(search_router)
app.include_router(chat_router)
app.include_router(history_router)

@app.get("/")
def health_check():
    return {
        "status": "Backend is running"
    }

@app.get("/db-test")
def db_test():
    corpus_col.insert_one({"name": "test corpus"})
    return {"status": "MongoDB connected"}

@app.get("/debug/db-info")
def db_info():
    return {
        "db_name": db.name,
        "collections": db.list_collection_names()
    }

@app.get("/debug/corpus-count")
def corpus_count():
    return {"count": corpus_col.count_documents({})}

@app.get("/debug/mongo-connection")
def mongo_connection():
    info = client.admin.command("buildInfo")
    return {
        "version": info["version"],
        "gitVersion": info["gitVersion"],
        "modules": info.get("modules", []),
        "address": str(client.address)
    }