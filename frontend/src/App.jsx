
import { useEffect, useState } from "react";
import API from "./services/api";

import DocumentUpload from "./components/DocumentUpload";
import Chatbot from "./components/Chatbot";

import "./App.css";

function App() {
    const [message, setMessage] = useState("");
    const [backendConnected, setBackendConnected] = useState(false);
    const [activeDocument, setActiveDocument] = useState(null);

    useEffect(() => {
        API.get("")
            .then((response) => {
                setMessage(response.data.message);
                setBackendConnected(true);
            })
            .catch((error) => {
                console.error("API Connection Error:", error);
                setMessage("Backend connection unavailable");
                setBackendConnected(false);
            });
    }, []);

    const handleUploadSuccess = (document) => {
        setActiveDocument({
            documentId: document.documentId,
            documentTitle: document.documentTitle
        });
    };

    return (
        <main className="app-container">

            <header className="app-header">
                <h1>AI Due Diligence Copilot</h1>

                <p>
                    Intelligent analysis of company documents
                </p>

                <div className="backend-status">
                    <span className="backend-status-dot"
                        style={{
                            background: backendConnected
                                ? "var(--success)"
                                : "var(--danger)"
                        }}
                    />
                    {message || "Connecting to backend..."}
                </div>
            </header>

            <DocumentUpload
                onUploadSuccess={handleUploadSuccess}
            />

            <Chatbot
                documentId={activeDocument?.documentId}
                documentTitle={activeDocument?.documentTitle}
            />

        </main>
    );
}

export default App;
