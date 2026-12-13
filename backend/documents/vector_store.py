
import os
import chromadb

from .embeddings import generate_embeddings


# Create persistent ChromaDB storage
BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

CHROMA_PATH = os.path.join(BASE_DIR, "chroma_db")

client = chromadb.PersistentClient(
    path=CHROMA_PATH
)


# Create or access collection
collection = client.get_or_create_collection(
    name="due_diligence_documents",
    metadata={"hnsw:space": "cosine"}
)


def store_document_chunks(document_id, title, chunks):
    """
    Generate embeddings and store chunks in ChromaDB.
    """

    if not chunks:
        return 0

    embeddings = generate_embeddings(chunks)

    ids = [
        f"document_{document_id}_chunk_{index}"
        for index in range(len(chunks))
    ]

    metadatas = [
        {
            "document_id": int(document_id),
            "title": str(title),
            "chunk_index": int(index)
        }
        for index in range(len(chunks))
    ]

    collection.upsert(
        ids=ids,
        documents=chunks,
        embeddings=embeddings,
        metadatas=metadatas
    )

    return len(chunks)


def delete_document_chunks(document_id):
    """
    Remove all vector records belonging to a document.
    """

    collection.delete(
        where={"document_id": int(document_id)}
    )
