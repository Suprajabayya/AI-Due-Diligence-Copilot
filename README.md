# AI-Due-Diligence-Copilot
# AI Due Diligence Copilot

An AI-powered document analysis application that helps users understand company reports and business documents through document-based question answering using Retrieval-Augmented Generation (RAG).

## Project Overview

AI Due Diligence Copilot allows users to upload PDF documents, extract and process their text, and ask questions about the uploaded content. It retrieves relevant information from the document and uses a locally running Large Language Model (LLM) to generate context-aware answers.

## Features

- **PDF Upload:** Upload company reports and business documents.
- **Text Extraction:** Extract text from PDF files using PyMuPDF.
- **Text Chunking:** Split extracted text into smaller sections for processing.
- **Semantic Embeddings:** Generate text embeddings using Sentence Transformers.
- **Vector Storage:** Store and retrieve document chunks using ChromaDB.
- **RAG-Based Question Answering:** Retrieve relevant document content and generate answers using Ollama.
- **Interactive Chatbot:** Ask questions about uploaded documents through a React interface.
- **Backend API:** Handle document uploads and chatbot requests using Django REST Framework.

## Technology Stack

| Component | Technology |
|---|---|
| Frontend | React.js, Vite, CSS |
| Backend | Python, Django, Django REST Framework |
| Database | MySQL |
| PDF Processing | PyMuPDF |
| Text Chunking | LangChain Text Splitters |
| Embeddings | Sentence Transformers |
| Vector Database | ChromaDB |
| Local LLM | Ollama (Llama 3.2 3B) |
| API Communication | Axios |

## Application Workflow

1. User uploads a PDF document.
2. Django extracts text from the PDF.
3. Extracted text is divided into smaller chunks.
4. Sentence Transformers converts the chunks into embeddings.
5. ChromaDB stores the chunks and their embeddings.
6. User asks a question through the chatbot.
7. The system retrieves relevant chunks using semantic similarity.
8. Ollama generates an answer based on the retrieved document content.
9. The answer is displayed in the React frontend.

## Project Structure

```text
AI-Due-Diligence-Copilot/
│
├── backend/
│   ├── config/
│   ├── accounts/
│   ├── documents/
│   ├── analysis/
│   ├── chatbot/
│   ├── reports/
│   ├── media/
│   ├── manage.py
│   └── chroma_db/
│
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── components/
│   │   ├── services/
│   │   ├── App.jsx
│   │   └── main.jsx
│   └── package.json
│
├── venv/
├── README.md
└── .gitignore
```

*Note: The `venv`, `media`, and `chroma_db` folders are local runtime data and should not be committed to GitHub.*

## Prerequisites

Install the following before running the application:

- Python 3.10 or later
- Node.js and npm
- MySQL 8
- Ollama

Download Ollama from: https://ollama.com/

Pull the required local model:

```bash
ollama pull llama3.2:3b
```

## Setup and Installation

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd AI-Due-Diligence-Copilot
```

### 2. Backend Setup

Create and activate a virtual environment:

```bash
python -m venv venv
venv\Scripts\activate
```

Install backend dependencies:

```bash
pip install -r backend/requirements.txt
```

Configure your MySQL database and credentials in Django settings.

Create a MySQL database named:

```sql
CREATE DATABASE due_diligence_db;
```

Run migrations:

```bash
cd backend
python manage.py migrate
```

Start the Django server:

```bash
python manage.py runserver
```

Backend URL: http://127.0.0.1:8000/

### 3. Frontend Setup

Open another terminal:

```bash
cd frontend
npm install
npm run dev
```

Frontend URL: http://localhost:5173/

### 4. Start Ollama

Make sure Ollama is running and the model is available:

```bash
ollama run llama3.2:3b
```

The application uses the local Ollama service to generate answers.

## Configuration

Update the database configuration in Django settings to match your local MySQL setup.

Do not upload database passwords, API keys, environment files, or other secrets to GitHub.

## Future Enhancements

- Automated financial and business risk identification.
- Company performance analysis.
- Due diligence report generation.
- Support for additional document formats.
- Improved handling of scanned PDFs using OCR.

## Author

**Supraja Bayya**

AI Due Diligence Copilot — Full Stack Development and RAG-Based Document Question Answering.
