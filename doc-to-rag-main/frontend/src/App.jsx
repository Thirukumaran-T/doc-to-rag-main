// frontend/frontend/src/App.jsx
import { useEffect, useState } from "react";
import Sidebar from "./components/Sidebar";
import ChatWindow from "./components/ChatWindow";
import api from "./api/api";
import FileUploadModel from "./components/FileUploadModal";

function App() {
  const [corpuses, setCorpuses] = useState([]);
  const [activeCorpus, setActiveCorpus] = useState(null);

  const fetchCorpuses = async () => {
    const res = await api.get("/api/corpus");
    setCorpuses(res.data);

    // auto select first corpus
    if (res.data.length && !activeCorpus) {
      setActiveCorpus(res.data[0]);
    }
  };

  useEffect(() => {
    fetchCorpuses();
  }, []);

  return (
    <div className="layout">
      <Sidebar
        corpuses={corpuses}
        activeCorpus={activeCorpus}
        setActiveCorpus={setActiveCorpus}
        refreshCorpuses={fetchCorpuses}
      />

      {/* <div className="main">
        <h2>
          {activeCorpus
            ? `Active Corpus: ${activeCorpus.name}`
            : "Select a Corpus"}
        </h2>
      </div> */}

      <div className="main">
        {/* <FileUploadModel activeCorpus={activeCorpus} /> */}
        <ChatWindow activeCorpus={activeCorpus} />
      </div>

      {/* <FileUploadModel activeCorpus={activeCorpus} />

      <ChatWindow activeCorpus={activeCorpus} /> */}
    </div>
  );
}

export default App;
