from src.generator import answer_question


def main():
    print("=" * 60)
    print("       ARABIC-ENGLISH RAG SYSTEM")
    print("=" * 60)

    question = input("\nEnter your question: ")

    answer = answer_question(question)

    print("\nGenerated Answer:")
    print("-" * 60)
    print(answer)
    print("-" * 60)


if __name__ == "__main__":
    main()