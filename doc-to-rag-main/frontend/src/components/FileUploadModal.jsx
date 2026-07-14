// frontend/frontend/src/components/FileUploadModel.jsx
import { useState } from "react";
import api from "../api/api";

export default function FileUploadModal({ corpus, onClose }) {
  const [file, setFile] = useState(null);
  const [loading, setLoading] = useState(false);
  const [message, setMessage] = useState("");

  const uploadFile = async () => {
    if (!file) {
      alert("Please choose a file");
      return;
    }

    const formData = new FormData();
    formData.append("file", file);

    setLoading(true);
    setMessage("");

    try {
      const res = await api.post(
        `/api/upload/${corpus.id}`,
        formData,
        { headers: { "Content-Type": "multipart/form-data" } }
      );

      setMessage(`✅ Uploaded (${res.data.chunksStored} chunks stored)`);
      setFile(null);
    } catch (err) {
      setMessage("❌ Upload failed");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="modal-overlay">
      <div className="modal">
        <h3 className="model-title">Upload file to “{corpus.name}”</h3>

        {/* File Picker */}
        <label className="file-picker">
          <input
            type="file"
            accept=".pdf,.txt"
            onChange={(e) => setFile(e.target.files[0])}
            hidden
          />
          <span className="file-picker-btn">
            {file ? "Change file" : "Choose file"}
          </span>
        </label>

        {/* File Name Preview */}
        {file && (
          <div className="file-preview">
            📄 <strong>{file.name}</strong>
            <span className="file-size">
              ({(file.size / 1024).toFixed(1)} KB)
            </span>
          </div>
        )}

        <button
          className="primary"
          onClick={uploadFile}
          disabled={loading}
        >
          {loading ? "Uploading..." : "Upload"}
        </button>

        {message && <p className="upload-msg">{message}</p>}

        <div className="modal-actions">
          <button className="cancel" onClick={onClose}>
            Close
          </button>
        </div>
      </div>
    </div>
  );
}
