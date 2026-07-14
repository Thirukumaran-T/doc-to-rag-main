# app/services/chat_service.py
from app.services.search_service import search_context
from app.rag.llm import generate_answer
from app.services.chat_history_service import save_message

USER_ID = "demo-user"  # temporary

def chat_with_corpus(question: str, corpus_id: str):
    # save user message
    save_message(USER_ID, corpus_id, "user", question)

    search_result = search_context(question, corpus_id)

    context = search_result["context"]
    sources = search_result["sources"]

    # print("🔎 Retrieved chunks:", len(sources))
    # print("📄 Context preview:", context[:300])

    if not context.strip():
        return {
            "answer": "I don't know",
            "sources": []
        }

    answer = generate_answer(context, question)

    # save bot message
    save_message(USER_ID, corpus_id, "bot", answer)

    return {
        "answer": answer,
        "sources": sources
    }
