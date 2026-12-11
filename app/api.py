
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from src.generator import answer_question
from src.ingestion_pipeline import initialize_vector_store


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Initialize the vector database at application startup
    initialize_vector_store()
    yield


app = FastAPI(
    title="Arabic-English RAG Assistant",
    description="A bilingual AI assistant that answers questions using uploaded documents.",
    version="1.0.0",
    lifespan=lifespan
)


class QuestionRequest(BaseModel):
    question: str = Field(
        ...,
        min_length=1,
        max_length=2000,
        description="Question in Arabic or English"
    )


class AnswerResponse(BaseModel):
    question: str
    answer: str


@app.get("/")
def home():
    return {"message": "Arabic-English RAG Assistant is running!"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.post("/ask", response_model=AnswerResponse)
def ask_question(request: QuestionRequest):
    question = request.question.strip()

    if not question:
        raise HTTPException(
            status_code=422,
            detail="Question cannot be empty."
        )

    try:
        answer = answer_question(question)
        return {
            "question": question,
            "answer": answer
        }
    except Exception as e:
        print(f"Error processing question: {e}")
        raise HTTPException(
            status_code=500,
            detail="An internal error occurred while processing your question."
        )


