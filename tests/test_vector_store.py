from src.embeddings import embedding_documents
import chromadb
from src.ingestion  import load_documents
from src.splitters import split_into_chunks
from config import PATH_DATA_FILE
from src.vector_store import store_vectors_in_chromadb

chroma_client = chromadb.PersistentClient(path="chroma_db")

collection = chroma_client.get_or_create_collection(
    name="rag_collection_Arabic_English"
)

def main():

    documents =load_documents(PATH_DATA_FILE)
    chunks =split_into_chunks(documents)
    vectors = embedding_documents(chunks)

    ids = [str(i) for i in range(len(chunks))]
    response = store_vectors_in_chromadb(chunks, vectors,ids)

    count_before = collection.count()

    store_vectors_in_chromadb(chunks, vectors, ids)

    count_after = collection.count()

    print(f"Records before: {count_before}")
    print(f"Records after: {count_after}")
    print(response)



if __name__== "__main__":
    main()

