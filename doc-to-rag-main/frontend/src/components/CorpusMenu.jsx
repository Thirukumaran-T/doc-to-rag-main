// frontend/src/components/CorpusMenu.jsx
import { useEffect, useRef, useState } from "react";
import FileUploadModal from "./FileUploadModal";
import RenameCorpusModal from "./RenameCorpusModal";
import DeleteCorpusModal from "./DeleteCorpusModal";

export default function CorpusMenu({ corpus, refreshCorpuses }) {
  const [open, setOpen] = useState(false);
  const [showUpload, setShowUpload] = useState(false);
  const [showRename, setShowRename] = useState(false);
  const [showDelete, setShowDelete] = useState(false);

  const menuRef = useRef(null);

  // ✅ Close dropdown when clicking outside
  useEffect(() => {
    const handleClickOutside = (e) => {
      if (menuRef.current && !menuRef.current.contains(e.target)) {
        setOpen(false);
      }
    };

    document.addEventListener("mousedown", handleClickOutside);
    return () => document.removeEventListener("mousedown", handleClickOutside);
  }, []);

  return (
    <div className="corpus-menu" ref={menuRef}>
      <button
        className="menu-btn"
        onClick={(e) => {
          e.stopPropagation();
          setOpen((prev) => !prev);
        }}
      >
        ⋮
      </button>

      {open && (
        <div className="menu-dropdown">
          <div onClick={() => { setShowUpload(true); setOpen(false); }}>
            📤 Upload File
          </div>

          <div onClick={() => { setShowRename(true); setOpen(false); }}>
            ✏ Rename
          </div>

          <div className="danger-item" onClick={() => { setShowDelete(true); setOpen(false); }}>
            🗑 Delete
          </div>
        </div>
      )}

      {showUpload && (
        <FileUploadModal corpus={corpus} onClose={() => setShowUpload(false)} />
      )}

      {showRename && (
        <RenameCorpusModal
          corpus={corpus}
          onClose={() => setShowRename(false)}
          onDone={refreshCorpuses}
        />
      )}

      {showDelete && (
        <DeleteCorpusModal
          corpus={corpus}
          onClose={() => setShowDelete(false)}
          onDone={refreshCorpuses}
        />
      )}
    </div>
  );
}
