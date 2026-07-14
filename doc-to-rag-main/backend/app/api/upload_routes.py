# app/api/upload_routes.py
from fastapi import APIRouter, UploadFile, File, HTTPException
from app.rag.loader import load_file
from app.rag.splitter import split_documents
from app.services.embedding_service import save_embeddings
import os
import shutil
import uuid
from chardet import detect

router = APIRouter(prefix="/api/upload", tags=["Upload"])

UPLOAD_DIR = "uploaded_files"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/{corpus_id}")
async def upload_file(corpus_id: str, file: UploadFile = File(...)):
    if not file.filename:
        raise HTTPException(status_code=400, detail="No file provided")

    filename = f"{uuid.uuid4()}_{file.filename}"
    file_path = os.path.join(UPLOAD_DIR, filename)

    try:
        # 1️⃣ Read raw bytes
        raw = await file.read()
        if not raw:
            raise HTTPException(status_code=400, detail="Empty file")

        # 2️⃣ Check file type and handle accordingly
        is_pdf = file.filename.lower().endswith('.pdf')
        
        if is_pdf:
            # For PDFs: write raw bytes directly (binary mode)
            with open(file_path, "wb") as f:
                f.write(raw)
        else:
            # For text files: detect encoding and rewrite as UTF-8
            detected = detect(raw)
            encoding = detected.get("encoding") or "utf-8"
            
            # Decode safely
            text = raw.decode(encoding, errors="ignore").strip()
            if not text:
                raise HTTPException(status_code=400, detail="Unreadable text file")
            
            # Rewrite file as clean UTF-8
            with open(file_path, "w", encoding="utf-8") as f:
                f.write(text)

        # 3️⃣ Existing pipeline
        docs = load_file(file_path)
        chunks = split_documents(docs)

        if not chunks:
            raise HTTPException(
                status_code=400,
                detail="No valid text chunks extracted"
            )

        count = save_embeddings(chunks, corpus_id)

        return {
            "message": "File processed successfully",
            "chunksStored": count
        }

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

    finally:
        if os.path.exists(file_path):
            os.remove(file_path)