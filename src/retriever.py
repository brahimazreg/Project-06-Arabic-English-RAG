import chromadb
from src.embeddings import embedding_question

chroma_client = chromadb.PersistentClient(path="chroma_db")

collection = chroma_client.get_or_create_collection(
    name="rag_collection_Arabic_English"
)


def retrieve_question(question, top_k=15):
    """Retrieve the most relevant chunks from ChromaDB."""

    if not isinstance(top_k, int) or top_k <= 0:
        raise ValueError("top_k must be a positive integer.")

    total_documents = collection.count()

    if total_documents == 0:
        return []

    # Avoid requesting more results than the collection contains.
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
            "metadata": metadata,
            "distance": distance
        })

    return retrieved_chunks