
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from src.generator import answer_question




app = FastAPI(
    title="Arabic-English RAG Assistant",
    description="A bilingual AI assistant that answers questions using uploaded documents.",
    version="1.0.0"
)


# Request model
class QuestionRequest(BaseModel):
    question: str = Field(
        ...,
        min_length=1,
        max_length=2000,
        description="Question in Arabic or English"
    )


# Response model
class AnswerResponse(BaseModel):
    question: str
    answer: str


@app.get("/")
def home():
    return {
        "message": "Arabic-English RAG Assistant is running!"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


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

    except Exception:
       
        raise HTTPException(
            status_code=500,
            detail="An internal error occurred while processing your question."
        )

