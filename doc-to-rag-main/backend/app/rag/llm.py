# app/rag/llm.py
import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

# Initialize Google Generative AI
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    raise RuntimeError("❌ GEMINI_API_KEY not found in environment")

genai.configure(api_key=GEMINI_API_KEY)
g_model = genai.GenerativeModel("gemini-2.5-flash")

def generate_answer(context: str, question: str) -> str:
    prompt = f"""Based on the following context, please answer the user's question. If the context doesn't contain enough information to answer the question, please say so.

Context:
{context}

User Question: {question}

Please provide a helpful and accurate answer based on the context provided."""
    
    try:
        response = g_model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        print(f"Error generating response: {e}")
        return "I apologize, but I encountered an error while generating a response."
