from src.ingestion import load_documents
from src.splitters import split_into_chunks

from config import PATH_DATA_FILE


def main():
    documents=load_documents(PATH_DATA_FILE)
    chunks = split_into_chunks(documents)

    print(f"number of chunks {len(chunks)}")
    print('---------------')
    for i, chunk in enumerate(chunks[:50], start=1):
        print(f"\nChunk {i}")
        print(f"Metadata: {chunk.metadata}")
        print("Content:")
        print("\n".join(chunk.page_content.splitlines()[:5]))
        print("=" * 70)

if __name__== "__main__":
    main()