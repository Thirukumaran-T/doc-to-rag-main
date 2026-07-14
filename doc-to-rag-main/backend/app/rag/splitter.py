# app/rag/splitter.py
from langchain_text_splitters import RecursiveCharacterTextSplitter

def split_documents(docs):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=100,
        separators=["\n\n", "\n", ".", " ", ""],  # 🔑 IMPORTANT
    )

    chunks = splitter.split_documents(docs)

    # 🛡️ Fallback: force split if still empty
    if not chunks:
        fallback_splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=50
        )
        chunks = fallback_splitter.split_documents(docs)

    return chunks
