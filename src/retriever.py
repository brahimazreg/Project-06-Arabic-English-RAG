
from src.embeddings import embedding_question
from src.vector_store import collection
from config import TOP_K_RESULT


def retrieve_question(question, top_k=TOP_K_RESULT):
    """Retrieve the most relevant chunks from ChromaDB."""

    if not isinstance(top_k, int) or top_k <= 0:
        raise ValueError("top_k must be a positive integer.")

    total_documents = collection.count()

    if total_documents == 0:
        return []

    n_results = min(top_k, total_documents)

    vector_question = embedding_question(question)

    results = collection.query(
        query_embeddings=[vector_question],
        n_results=n_results
    )

    documents = results["documents"][0]
    metadatas = results["metadatas"][0]
    distances = results["distances"][0]

    retrieved_chunks = []

    for document, metadata, distance in zip(
        documents, metadatas, distances
    ):
        retrieved_chunks.append({
            "content": document,
            "metadata": metadata or {},
            "distance": distance
        })

    return retrieved_chunks
