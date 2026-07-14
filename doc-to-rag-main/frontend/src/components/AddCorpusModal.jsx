// frontend/frontend/src/components/AddCorpusModal.jsx
import { useState } from "react";
import api from "../api/api";

export default function AddCorpusModal({ onClose, onCreated }) {
  const [name, setName] = useState("");
  const [description, setDescription] = useState("");

  const createCorpus = async () => {
    if (!name.trim()) return alert("Corpus name required");

    await api.post("/api/corpus", {
      name,
      description,
    });

    onCreated();
    onClose();
  };

  return (
    <div className="modal-overlay">
      <div className="modal">
        <h3 className="model-title">Create Corpus</h3>

        <input
          placeholder="Corpus Name"
          value={name}
          onChange={(e) => setName(e.target.value)}
        />

        <textarea
          placeholder="Description (optional)"
          value={description}
          onChange={(e) => setDescription(e.target.value)}
        />

        <div className="modal-actions">
          <button onClick={createCorpus}>Create</button>
          <button className="cancel" onClick={onClose}>
            Cancel
          </button>
        </div>
      </div>
    </div>
  );
}
