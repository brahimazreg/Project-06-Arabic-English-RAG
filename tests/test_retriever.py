
import chromadb

from src.retriever import retrieve_question

chroma_client = chromadb.PersistentClient(path="chroma_db")

collection = chroma_client.get_or_create_collection(
    name="rag_collection_Arabic_English")

# Test	Question
# English → English	What are the benefits of artificial intelligence in education?
# Arabic → Arabic	ما هي فوائد الذكاء الاصطناعي في التعليم؟
# English → Arabic	How can farmers conserve water?
# Arabic → English	كيف يمكن للطاقة المتجددة تقليل انبعاثات الغازات الدفيئة؟

def main():

    #question = "What are the benefits of artificial intelligence in education?"
    #question= "ما هي فوائد الذكاء الاصطناعي في التعليم؟"
    question = "How can farmers conserve water?"
    #question= "كيف يمكن للطاقة المتجددة تقليل انبعاثات الغازات الدفيئة؟"


    response = retrieve_question(question, 15)

    print(f"Question: {question}")
    print(f"Number of retrieved documents: {len(response)}")

    print("=" * 70)

    for i, document in enumerate(response, start=1):
        print(f"\nRetrieved document {i}")
        print(f"Content: {document['content']}")
        print(f"Metadata: {document['metadata']}")
        print("-" * 70)


if __name__ == "__main__":
    main()