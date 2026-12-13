
from documents.embeddings import generate_query_embedding
from documents.vector_store import collection


def retrieve_relevant_chunks(question, document_id=None, top_k=3):
    """
    Retrieve the most relevant chunks from ChromaDB.
    """

    total_chunks = collection.count()

    if total_chunks == 0:
        return []

    query_embedding = generate_query_embedding(question)

    query_arguments = {
        "query_embeddings": [query_embedding],
        "n_results": min(top_k, total_chunks),
        "include": [
            "documents",
            "metadatas",
            "distances"
        ]
    }

    if document_id is not None:
        query_arguments["where"] = {
            "document_id": int(document_id)
        }

    results = collection.query(**query_arguments)

    retrieved_chunks = []

    documents = results.get("documents") or [[]]
    metadatas = results.get("metadatas") or [[]]
    distances = results.get("distances") or [[]]

    if not documents or not documents[0]:
        return []

    for text, metadata, distance in zip(
        documents[0],
        metadatas[0],
        distances[0]
    ):
        retrieved_chunks.append({
            "text": text,
            "document_id": metadata["document_id"],
            "title": metadata["title"],
            "chunk_index": metadata["chunk_index"],
            "distance": float(distance)
        })

    retrieved_chunks.sort(
        key=lambda item: item["distance"]
    )

    return retrieved_chunks
