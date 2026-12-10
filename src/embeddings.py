
import os
from dotenv import load_dotenv
from langchain_cohere import CohereEmbeddings
from config import EMBEDDING_MODEL_NAME

load_dotenv()

COHERE_API_KEY = os.getenv("COHERE_API_KEY")


def get_embedding_model():
    """Initialize the Cohere embedding model."""

    if not COHERE_API_KEY:
        raise ValueError("Missing COHERE_API_KEY in .env file")

    embedding_model = CohereEmbeddings(
        model=EMBEDDING_MODEL_NAME,
        cohere_api_key=COHERE_API_KEY
    )

    return embedding_model

def embedding_documents(chunks):
    texts = [chunk.page_content for chunk in chunks]

    embedding_model=get_embedding_model()

    vectors = embedding_model.embed_documents(texts)

    return vectors


def embedding_question(question):
    embedding_model = get_embedding_model()
    vector_question = embedding_model.embed_query(question)

    return vector_question
