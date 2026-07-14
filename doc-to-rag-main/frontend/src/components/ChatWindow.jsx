// frontend/frontend/src/components/ChatWindow.jsx
import { useEffect, useRef, useState } from "react";
import api from "../api/api";

export default function ChatWindow({ activeCorpus }) {
  const [messagesByCorpus, setMessagesByCorpus] = useState({});
  const [input, setInput] = useState("");
  const [loading, setLoading] = useState(false);

  const bottomRef = useRef(null);
  const corpusId = activeCorpus?.id;

  /* ======================================================
     1️⃣ LOAD CHAT HISTORY WHEN CORPUS CHANGES
  ====================================================== */
  useEffect(() => {
    if (!activeCorpus) return;

    const loadHistory = async () => {
      try {
        const res = await api.get(`/api/history/${activeCorpus.id}`);

        setMessagesByCorpus((prev) => ({
          ...prev,
          [activeCorpus.id]: res.data || [],
        }));
      } catch (err) {
        console.error("Failed to load chat history", err);
      }
    };

    loadHistory();
  }, [activeCorpus]);

  /* ======================================================
     2️⃣ AUTO SCROLL TO BOTTOM
  ====================================================== */
  const messages = corpusId ? messagesByCorpus[corpusId] || [] : [];

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages, loading]);

  /* ======================================================
     3️⃣ ADD MESSAGE TO CURRENT CORPUS
  ====================================================== */
  const addMessage = (role, text) => {
    if (!corpusId) return;

    setMessagesByCorpus((prev) => ({
      ...prev,
      [corpusId]: [...(prev[corpusId] || []), { role, text }],
    }));
  };

  /* ======================================================
     4️⃣ SEND MESSAGE
  ====================================================== */
  const sendMessage = async () => {
    if (!input.trim()) return;

    if (!corpusId) {
      alert("Select a corpus first");
      return;
    }

    const question = input;
    setInput("");
    addMessage("user", question);
    setLoading(true);

    try {
      const res = await api.post("/api/chat", {
        corpusId,
        question,
      });

      addMessage("bot", res.data.answer);
    } catch (err) {
      addMessage("bot", "❌ Error getting response");
    } finally {
      setLoading(false);
    }
  };

  /* ======================================================
     5️⃣ RENDER
  ====================================================== */
  return (
    <div className="chat-container">
      {/* ===== HEADER ===== */}
      <div className="chat-header">
        {activeCorpus ? (
          <>
            {activeCorpus.name}
            <span> • Knowledge Base</span>
          </>
        ) : (
          "Select a corpus to start chatting"
        )}
      </div>

      {/* ===== MESSAGES ===== */}
      <div className="chat-messages">
        {messages.map((msg, idx) => (
          <div key={idx} className={`chat-message ${msg.role}`}>
            {msg.text}
          </div>
        ))}

        {loading && (
          <div className="chat-message bot">🤖 Thinking...</div>
        )}

        <div ref={bottomRef} />
      </div>

      {/* ===== INPUT (STICKY) ===== */}
      <div className="chat-input">
        <input
          placeholder="Ask something..."
          value={input}
          disabled={loading}
          onChange={(e) => setInput(e.target.value)}
          onKeyDown={(e) => e.key === "Enter" && sendMessage()}
        />
        <button onClick={sendMessage} disabled={loading}>
          Send
        </button>
      </div>
    </div>
  );
}
