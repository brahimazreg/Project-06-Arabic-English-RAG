# Project 06 — Arabic-English RAG

## Project Overview

Build a bilingual Retrieval-Augmented Generation (RAG) application that answers questions in Arabic and English using information retrieved from uploaded documents.

## Current Status — 10 December 2026

**Completed: Core RAG prototype**

- [x] Created synthetic Arabic and English test documents.
- [x] Implemented document ingestion: TXT, PDF, DOCX.
- [x] Implemented document chunking.
- [x] Integrated Cohere multilingual embeddings.
- [x] Integrated ChromaDB vector storage.
- [x] Implemented semantic retrieval.
- [x] Integrated Groq LLM using LangChain.
- [x] Implemented bilingual prompt instructions.
- [x] Created interactive command-line application (`main.py`).
- [x] Tested English question → English answer.
- [x] Tested Arabic question → Arabic answer.
- [x] Demonstrated cross-language retrieval.
- [x] Tested questions outside the knowledge base.
- [x] Created GitHub repository.
- [x] Added `.gitignore` and MIT license.
- [x] Committed and pushed project to GitHub.

**GitHub repository:**

https://github.com/brahimazreg/Project-06-Arabic-English-RAG

## Existing Project Architecture

```text
Project-06-Arabic-English-RAG/
│
├── data/
├── src/
│   ├── ingestion.py
│   ├── splitters.py
│   ├── embeddings.py
│   ├── vector_store.py
│   ├── retriever.py
│   └── generator.py
│
├── tests/
├── config.py
├── main.py
├── progress.md
├── pyproject.toml
├── uv.lock
└── .gitignore
```

## Next Development Phase — FastAPI, Streamlit and Deployment

### Phase 1: FastAPI Backend

- [ ] Install FastAPI and Uvicorn.
- [ ] Create `api.py` or an `api/` package.
- [ ] Create a Pydantic request model for user questions.
- [ ] Implement a `/ask` POST endpoint.
- [ ] Connect the endpoint to `answer_question()` from `src/generator.py`.
- [ ] Implement error handling.
- [ ] Test endpoints using FastAPI Swagger UI (`/docs`).

### Phase 2: Streamlit Frontend

- [ ] Install Streamlit and Requests.
- [ ] Create `app.py`.
- [ ] Build a simple chat interface.
- [ ] Support Arabic and English questions.
- [ ] Display generated answers.
- [ ] Display source filenames.
- [ ] Connect Streamlit to the FastAPI `/ask` endpoint.
- [ ] Test the complete frontend/backend integration.

### Phase 3: Application Testing

- [ ] Test English questions.
- [ ] Test Arabic questions.
- [ ] Test cross-language retrieval and generation.
- [ ] Test out-of-domain questions.
- [ ] Test API errors and empty responses.
- [ ] Verify source attribution.

### Phase 4: Deployment

- [ ] Choose hosting platforms for FastAPI and Streamlit.
- [ ] Prepare production dependencies.
- [ ] Configure API keys as deployment environment variables.
- [ ] Configure persistent vector database storage or a suitable hosted vector database.
- [ ] Deploy FastAPI.
- [ ] Deploy Streamlit.
- [ ] Configure the frontend to use the deployed backend URL.
- [ ] Test the public application.

### Phase 5: Portfolio Preparation

- [ ] Write a professional README.
- [ ] Add the system architecture diagram.
- [ ] Add screenshots of the application.
- [ ] Document installation and usage.
- [ ] Document technologies and project objectives.
- [ ] Add deployment link.
- [ ] Document known limitations and future improvements.

## Important Technical Notes

- Existing RAG pipeline should be reused rather than rewritten.
- `.env`, `.venv/`, and `chroma_db/` must not be committed.
- Never expose Groq or Cohere API keys in GitHub.
- Current test documents contain repeated content across formats, which can affect retrieval ranking.
- Similarity filtering and duplicate detection remain possible future improvements.
- Ensure the vector database is available after deployment; local storage must not be assumed to persist on hosting platforms.

## Tomorrow's Starting Point

1. Open the project in VS Code.
2. Activate the existing virtual environment.
3. Pull the latest GitHub changes.
4. Install FastAPI and Uvicorn.
5. Start building and testing the FastAPI backend.
6. Continue with Streamlit only after the backend works.

### GitHub workflow

Before starting:

```powershell
git pull origin main
```

After completing a development milestone:

```powershell
git add .
git commit -m "Add FastAPI backend"
git push
```

**Next immediate task:** Build and test the FastAPI backend without changing the existing RAG pipeline.