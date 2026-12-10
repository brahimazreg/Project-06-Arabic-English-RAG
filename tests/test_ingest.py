from src.ingestion import load_documents
from config import PATH_DATA_FILE



def main():
    documents = load_documents(PATH_DATA_FILE)

    print(f"Number of documents loaded: {len(documents)}")

    for document in documents:
        print("\nFirst 5 lines:")
        print("\n".join(document.page_content.splitlines()[:5]))
        print("=" * 70)


if __name__ == "__main__":
    main()