
from src.ingestion import load_documents
from src.splitters import split_into_chunks
from src.embeddings import embedding_documents
from src.vector_store import collection, store_vectors_in_chromadb
from config import PATH_DATA_FILE


def initialize_vector_store():
    """Populate ChromaDB only when the collection is empty."""

    count = collection.count()

    if count > 0:
        print(f"ChromaDB already contains {count} chunks. Skipping ingestion.")
        return

    print("Starting document ingestion...")

    documents = load_documents(PATH_DATA_FILE)

    if not documents:
        print("No documents found in the data directory.")
        return

    chunks = split_into_chunks(documents)

    if not chunks:
        print("No chunks were generated.")
        return

    vectors = embedding_documents(chunks)

    ids = [str(i) for i in range(len(chunks))]

    result = store_vectors_in_chromadb(chunks, vectors, ids)

    print(result)
    print(f"ChromaDB now contains {collection.count()} chunks.")
