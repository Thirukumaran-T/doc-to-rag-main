// frontend/frontend/src/components/DeleteCorpusModal.jsx
import api from "../api/api";

export default function DeleteCorpusModal({ corpus, onClose, onDone }) {
  const remove = async () => {
    await api.delete(`/api/corpus/${corpus.id}`);
    onDone();
    onClose();
  };

  return (
    <div className="modal-overlay">
      <div className="modal">
        <h3 className="model-title">Delete “{corpus.name}”?</h3>
        <p className="model-title">Click the Button to confirm</p>

        <div className="modal-actions">
          <button className="danger" onClick={remove}>Delete</button>
          <button className="cancel" onClick={onClose}>Cancel</button>
        </div>
      </div>
    </div>
  );
}
