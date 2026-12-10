from langchain_groq import ChatGroq
from config import LLM_MODEL_NAME, PROMPT
from dotenv import load_dotenv
import os

from src.retriever import retrieve_question

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")


def get_llm():
    """Initialize the Groq language model."""

    if not GROQ_API_KEY:
        raise ValueError("Missing GROQ_API_KEY in .env file")

    llm = ChatGroq(
        model=LLM_MODEL_NAME,
        groq_api_key=GROQ_API_KEY,
        temperature=0
    )

    return llm


def format_context(documents):
    """Combine document content and source information."""

    context_parts = []

    for document in documents:
        metadata = document.get("metadata", {})

        source = metadata.get("source", "Unknown source")
        content = document.get("content", "")

        context_parts.append(
            f"Source: {source}\n"
            f"Content: {content}"
        )

    return "\n\n".join(context_parts)


def generate_answer(question, documents):
    """Generate an answer using the retrieved documents."""

    if not documents:
        return (
            "لا تتوفر معلومات كافية للإجابة عن هذا السؤال."
            if any("\u0600" <= char <= "\u06FF" for char in question)
            else "I don't have enough information to answer this question."
        )

    llm = get_llm()

    context = format_context(documents)

    prompt = PROMPT.format(
        context=context,
        question=question
    )

    response = llm.invoke(prompt)

    return response.content


def answer_question(question):
    """Retrieve relevant documents and generate an answer."""

    documents = retrieve_question(question)

    answer = generate_answer(question, documents)

    return answer