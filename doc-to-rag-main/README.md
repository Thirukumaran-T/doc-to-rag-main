# doc-to-rag

Full-Stack AI System | FastAPI · React · MongoDB Vector Search

A production-ready Retrieval-Augmented Generation (RAG) application that enables users to create multiple knowledge corpuses, upload documents, and interact with them via an AI chat interface.
Designed with clean architecture, scalability, and real-world SaaS patterns.

This project demonstrates end-to-end ownership of an AI product:

✔ Backend API design
✔ Vector databases & semantic search
✔ RAG architecture
✔ Scalable data modeling
✔ Modern frontend UX
✔ Real-world error handling
✔ Production-ready structure

🚀 Key Capabilities
🔹 Multi-Corpus Knowledge System

Create unlimited corpuses (knowledge bases)

Each corpus has isolated documents, embeddings, and chat history

Switching corpuses instantly switches context and conversation

🔹 Document Upload & Processing

Upload .pdf and .txt files

Automatic text extraction and chunking

Robust handling of encodings (UTF-8, multilingual text)

Embeddings generated and stored efficiently

🔹 Retrieval-Augmented Generation (RAG)

Semantic search using MongoDB Atlas Vector Search

Context retrieval via cosine similarity

LLM answers generated strictly from retrieved context

Prevents hallucination using controlled prompting

🔹 Persistent AI Chat

Chat history stored per corpus in MongoDB

History survives page refresh

Clean chat UX:

User messages → right

Bot responses → left

Sticky input bar

🔹 Modern, Recruiter-Grade UI

React + Vite frontend

Clean sidebar navigation

Corpus menu (Upload / Rename / Delete)

Responsive modals & dropdowns

UX inspired by ChatGPT / SaaS dashboards

🧱 Technical Stack
Frontend
React (Vite)
Custom CSS
Axios for API communication

Backend
FastAPI
Clean service-based architecture
Async-ready endpoints
Robust error handling

Database
MongoDB Atlas
Vector Search index for embeddings
Optimized collections:
corpora
embeddings
chat_history

AI / NLP
Sentence embeddings
Context chunking
Retrieval-augmented prompting
LLM abstraction

⚙️ How It Works

1. User creates a corpus

2. Uploads documents to the corpus

3. Documents → chunks → embeddings

4. Embeddings stored in MongoDB

5. User asks a question

6. Relevant chunks retrieved via vector search

7. LLM generates answer using only retrieved context

8. Chat stored per corpus

This project showcases:

-> System thinking

-> Production-level design

-> End-to-end execution