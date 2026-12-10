from src.embeddings import get_embedding_model,embedding_documents,embedding_question

from src.ingestion  import load_documents
from src.splitters import split_into_chunks
from config import PATH_DATA_FILE



def main():

    documents =load_documents(PATH_DATA_FILE)
    chunks =split_into_chunks(documents)
    vectors = embedding_documents(chunks)
    print(f"Number of chunks: {len(chunks)}")
    print(f"Number of vectors: {len(vectors)}")
    print(f"Embedding dimension: {len(vectors[0])}")
    print(f"First 5 values: {vectors[0][:5]}")

if __name__== "__main__":
    main()

