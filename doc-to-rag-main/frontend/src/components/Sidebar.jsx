// frontend/frontend/src/components/Sidebar.jsx
import { useState } from "react";
import AddCorpusModal from "./AddCorpusModal";
import CorpusMenu from "./CorpusMenu";

export default function Sidebar({
  corpuses,
  activeCorpus,
  setActiveCorpus,
  refreshCorpuses,
}) {
  const [showModal, setShowModal] = useState(false);

  return (
    <div className="sidebar">
      <button className="add-btn" onClick={() => setShowModal(true)}>
        + Add Corpus
      </button>

      <div className="corpus-list">
        {corpuses.map((corpus) => (
          <div
            className={`corpus-item ${activeCorpus?.id === corpus.id ? "active" : ""}`}
            onClick={() => setActiveCorpus(corpus)}
          >
            <span>{corpus.name}</span>
          
            <div className="corpus-menu">
              <CorpusMenu 
                corpus={corpus}
                refreshCorpuses={refreshCorpuses}
              />
            </div>
          </div>
          
        ))}
      </div>

      {showModal && (
        <AddCorpusModal
          onClose={() => setShowModal(false)}
          onCreated={refreshCorpuses}
        />
      )}
    </div>
  );
}
