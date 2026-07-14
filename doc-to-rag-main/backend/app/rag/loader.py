# app/rag/loader.py
from langchain_community.document_loaders import PyPDFLoader, TextLoader
import os

def load_file(file_path: str):
    if file_path.endswith(".pdf"):
        loader = PyPDFLoader(file_path)
        return loader.load()

    if file_path.endswith(".txt"):
        loader = TextLoader(file_path, encoding="utf-8")
        return loader.load()

    raise ValueError("Unsupported file type")