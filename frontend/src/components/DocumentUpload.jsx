
import { useState } from "react";
import API from "../services/api";

function DocumentUpload({ onUploadSuccess }) {

    const [title, setTitle] = useState("");
    const [file, setFile] = useState(null);
    const [message, setMessage] = useState("");
    const [loading, setLoading] = useState(false);
    const [uploadSuccess, setUploadSuccess] = useState(false);

    const handleUpload = async (e) => {
        e.preventDefault();

        if (!title.trim() || !file) {
            setMessage("Please enter a document title and select a PDF.");
            setUploadSuccess(false);
            return;
        }

        if (!file.name.toLowerCase().endsWith(".pdf")) {
            setMessage("Please select a valid PDF file.");
            setUploadSuccess(false);
            return;
        }

        const formData = new FormData();
        formData.append("title", title.trim());
        formData.append("file", file);

        setLoading(true);
        setMessage("");
        setUploadSuccess(false);

        try {
            const response = await API.post("upload/", formData);

            console.log("DJANGO API RESPONSE:", response.data);

            setMessage(
                response.data.message ||
                "Document uploaded successfully!"
            );

            // Pass document information to App.jsx
            if (onUploadSuccess) {
                onUploadSuccess({
                    documentId: response.data.document_id,
                    documentTitle: response.data.title,
                });
            }

            setUploadSuccess(true);
            setTitle("");
            setFile(null);

            // Reset the file input
            e.target.reset();

        } catch (error) {
            console.error("Upload Error:", error);

            setMessage(
                error.response?.data?.error ||
                "Document upload failed. Please try again."
            );

            setUploadSuccess(false);

        } finally {
            setLoading(false);
        }
    };

    return (
        <section className="upload-container">

            <div className="upload-heading">
                <h2>Company Documents</h2>

                <p>
                    Upload your company reports to begin AI-powered
                    due diligence analysis.
                </p>
            </div>

            <form
                onSubmit={handleUpload}
                className="upload-form"
            >

                <input
                    type="text"
                    placeholder="Enter document title"
                    value={title}
                    onChange={(e) => setTitle(e.target.value)}
                />

                <input
                    type="file"
                    accept=".pdf,application/pdf"
                    onChange={(e) =>
                        setFile(e.target.files[0] || null)
                    }
                />

                <button
                    type="submit"
                    disabled={loading}
                >
                    {loading
                        ? "Processing Document..."
                        : "Upload Document"}
                </button>

            </form>

            {message && (
                <p className="upload-message">
                    {message}
                </p>
            )}

            {uploadSuccess && (
                <div className="upload-success">

                    <span className="success-indicator">
                        ✓
                    </span>

                    <div>
                        <strong>
                            Document processed successfully
                        </strong>

                        <p>
                            Your document is ready for AI analysis.
                        </p>
                    </div>

                </div>
            )}

        </section>
    );
}

export default DocumentUpload;
