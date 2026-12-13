
import { useState } from "react";
import API from "../services/api";
import "./Chatbot.css";

function Chatbot({ documentId, documentTitle }) {
    const [question, setQuestion] = useState("");
    const [messages, setMessages] = useState([]);
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState("");

    const handleAsk = async (e) => {
        e.preventDefault();

        if (!question.trim()) {
            return;
        }

        if (!documentId) {
            setError("Please upload and process a company document first.");
            return;
        }

        const userQuestion = question.trim();

        setMessages((previous) => [
            ...previous,
            {
                role: "user",
                content: userQuestion
            }
        ]);

        setQuestion("");
        setError("");
        setLoading(true);

        try {
            const response = await API.post("chatbot/ask/", {
                question: userQuestion,
                document_id: Number(documentId)
            });

            setMessages((previous) => [
                ...previous,
                {
                    role: "assistant",
                    content: response.data.answer,
                    sources: response.data.sources || []
                }
            ]);

        } catch (err) {
            console.error("Chatbot error:", err);

            setError(
                err.response?.data?.error ||
                "Unable to generate an answer. Please try again."
            );

        } finally {
            setLoading(false);
        }
    };

    return (
        <section className="copilot-container">

            <div className="copilot-header">
                <div className="copilot-brand">
                    <div className="copilot-icon">✦</div>

                    <div>
                        <h2>AI Due Diligence Copilot</h2>
                        <p>Your intelligent document analysis assistant</p>
                    </div>
                </div>

                <div className="copilot-status">
                    <span className="status-dot"></span>
                    AI Assistant
                </div>
            </div>

            <div className="active-document">
                <div className="document-icon">PDF</div>

                <div className="document-details">
                    <span className="document-label">
                        ACTIVE DOCUMENT
                    </span>

                    <strong>
                        {documentTitle || "No document selected"}
                    </strong>

                    <small>
                        {documentId
                            ? "Document processed and ready for questions"
                            : "Upload a PDF to start your analysis"}
                    </small>
                </div>

                {documentId && (
                    <span className="ready-badge">
                        <span className="status-dot"></span>
                        Ready
                    </span>
                )}
            </div>

            <div className="chat-area">

                {messages.length === 0 && (
                    <div className="welcome-screen">

                        <div className="welcome-icon">✦</div>

                        <h3>What would you like to investigate?</h3>

                        <p>
                            Ask questions about financial performance,
                            business risks, legal matters, operations,
                            or other information in your uploaded report.
                        </p>

                        <div className="suggestion-list">
                            {[
                                "What is the company's revenue?",
                                "Identify the major financial risks.",
                                "Summarize the company's performance.",
                                "What important information is missing?"
                            ].map((suggestion, index) => (
                                <button
                                    type="button"
                                    className="suggestion-button"
                                    key={index}
                                    onClick={() => setQuestion(suggestion)}
                                    disabled={!documentId || loading}
                                >
                                    {suggestion}
                                    <span>↗</span>
                                </button>
                            ))}
                        </div>

                    </div>
                )}

                {messages.map((message, index) => (
                    <div
                        className={`message-row ${message.role}`}
                        key={index}
                    >
                        {message.role === "assistant" && (
                            <div className="message-avatar">✦</div>
                        )}

                        <div className="message-content">
                            <span className="message-author">
                                {message.role === "user"
                                    ? "You"
                                    : "AI Copilot"}
                            </span>

                            <div className="message-bubble">
                                {message.content}
                            </div>

                            {message.role === "assistant" &&
                                message.sources?.length > 0 && (
                                    <div className="source-list">
                                        <span className="source-heading">
                                            Sources
                                        </span>

                                        {[
                                            ...new Map(
                                                message.sources.map(
                                                    (source) => [
                                                        source.document_id,
                                                        source
                                                    ]
                                                )
                                            ).values()
                                        ].map((source, sourceIndex) => (
                                            <div
                                                className="source-card"
                                                key={sourceIndex}
                                            >
                                                <span className="source-file-icon">
                                                    PDF
                                                </span>

                                                <span>
                                                    {source.title}
                                                </span>
                                            </div>
                                        ))}
                                    </div>
                                )}
                        </div>
                    </div>
                ))}

                {loading && (
                    <div className="message-row assistant">
                        <div className="message-avatar">✦</div>

                        <div className="message-content">
                            <span className="message-author">
                                AI Copilot
                            </span>

                            <div className="message-bubble typing">
                                Analyzing your document
                                <span className="typing-dots">
                                    <i></i>
                                    <i></i>
                                    <i></i>
                                </span>
                            </div>
                        </div>
                    </div>
                )}

                <div className="chat-bottom"></div>
            </div>

            {error && (
                <div className="chat-error">
                    {error}
                </div>
            )}

            <form className="chat-input-area" onSubmit={handleAsk}>
                <div className="chat-input-wrapper">
                    <textarea
                        value={question}
                        onChange={(e) => setQuestion(e.target.value)}
                        placeholder={
                            documentId
                                ? "Ask anything about your company document..."
                                : "Upload a document to start asking questions..."
                        }
                        disabled={!documentId || loading}
                        rows={2}
                        onKeyDown={(e) => {
                            if (
                                e.key === "Enter" &&
                                !e.shiftKey
                            ) {
                                e.preventDefault();
                                handleAsk(e);
                            }
                        }}
                    />

                    <button
                        type="submit"
                        className="send-button"
                        disabled={!documentId || loading || !question.trim()}
                    >
                        {loading ? "..." : "↑"}
                    </button>
                </div>

                <p className="input-disclaimer">
                    AI-generated responses should be verified against
                    the original document before making decisions.
                </p>
            </form>

        </section>
    );
}

export default Chatbot;
