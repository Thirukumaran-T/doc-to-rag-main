// frontend/frontend/src/components/RenameCorpusModal.jsx
import { useState } from "react";
import api from "../api/api";

export default function RenameCorpusModal({ corpus, onClose, onDone }) {
  const [name, setName] = useState(corpus.name);

  const save = async () => {
    await api.put(`/api/corpus/${corpus.id}`, { name });
  
    if (typeof onDone === "function") {
      onDone();
    }
  
    onClose();
  };

  return (
    <div className="modal-overlay">
      <div className="modal">
        <h3 className="model-title">Rename Corpus</h3>

        <input
          value={name}
          onChange={(e) => setName(e.target.value)}
        />

        <div className="modal-actions">
          <button className="primary" onClick={save}>Save</button>
          <button className="cancel" onClick={onClose}>Cancel</button>
        </div>
      </div>
    </div>
  );
}
