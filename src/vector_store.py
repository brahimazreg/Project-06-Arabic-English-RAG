import chromadb

from config import VECTOR_STORE_PATH
import os 
chroma_client = chromadb.PersistentClient(
    path=VECTOR_STORE_PATH
)

collection = chroma_client.get_or_create_collection(
    name="rag_collection_Arabic_English",
    metadata={"hnsw:space": "cosine"}
)

def store_vectors_in_chromadb(chunks, vectors, ids):
    """
    Store chunks, embeddings, and metadata in ChromaDB.
    """

    if not (len(chunks) == len(vectors) == len(ids)):
        raise ValueError(
            "Chunks, vectors, and IDs must have the same length."
        )

    if not chunks:
        return "No chunks to store."

    documents = [chunk.page_content for chunk in chunks]

    metadatas = [
        {
            key: str(value)
            for key, value in chunk.metadata.items()
            if value is not None
        }
        for chunk in chunks
    ]

    collection.upsert(
        ids=ids,
        embeddings=vectors,
        documents=documents,
        metadatas=metadatas
    )

    return f"{len(chunks)} vectors saved in ChromaDB."
