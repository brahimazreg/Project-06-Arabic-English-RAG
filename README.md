# Arabic-English RAG Assistant

A bilingual Retrieval-Augmented Generation (RAG) application that
answers questions in **English and Arabic** using information retrieved
from uploaded documents.

The project combines multilingual semantic search with a large language
model to generate answers grounded in document content, with source
references included in the response.

![Arabic-English RAG application icon](assets/arabic_english.png)

## Features

-   **Bilingual question answering:** Ask questions in English or Arabic
    and receive answers in the corresponding language.
-   **Document ingestion:** Supports TXT, PDF, and DOCX documents.
-   **Text chunking:** Splits documents into smaller passages for
    retrieval.
-   **Multilingual embeddings:** Uses Cohere multilingual embeddings.
-   **Vector storage:** Stores and searches document embeddings with
    ChromaDB.
-   **Semantic retrieval:** Retrieves passages relevant to a user's
    question, including cross-language retrieval.
-   **LLM generation:** Uses Groq through LangChain to generate answers
    based on retrieved context.
-   **Source attribution:** Answers include references to the source
    documents.
-   **FastAPI backend:** Exposes the RAG pipeline through an HTTP API.
-   **Streamlit frontend:** Provides a simple bilingual chat interface.

## Architecture

``` text
                 User
                  |
                  v
       Streamlit chat interface
          app/streamlit_app.py
                  |
             HTTP POST
                  |
                  v
           FastAPI backend
              app/api.py
                  |
                  v
        answer_question()
          src/generator.py
                  |
          +-------+-------+
          |               |
          v               v
      Retriever       Groq LLM
          |
          v
       ChromaDB
          ^
          |
  Cohere multilingual
      embeddings
          ^
          |
  TXT / PDF / DOCX files
```

The Streamlit frontend sends questions to the FastAPI backend. FastAPI
calls the existing `answer_question()` function, which uses the RAG
pipeline to retrieve relevant document content and generate an answer.

## Technology Stack

  Component                           Technology
  ----------------------------------- --------------------------------
  Programming language                Python
  API backend                         FastAPI
  API server                          Uvicorn
  Frontend                            Streamlit
  HTTP requests                       Requests
  Data validation                     Pydantic
  LLM integration                     LangChain
  Language model provider             Groq
  Embeddings                          Cohere multilingual embeddings
  Vector database                     ChromaDB
  Project and dependency management   uv

## Project Structure

``` text
Project-06-Arabic-English-RAG/
│
├── app/
│   ├── __init__.py
│   ├── api.py
│   └── streamlit_app.py
│
├── assets/
│   └── arabic_english.png
│
├── data/
│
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
├── .gitignore
└── README.md
```

The `src/` directory contains the reusable RAG pipeline. The `app/`
directory contains the API and user interface.

## Requirements

-   Python version compatible with the dependencies declared in
    `pyproject.toml`.
-   A [Groq API key](https://console.groq.com/).
-   A [Cohere API key](https://dashboard.cohere.com/).
-   [uv](https://docs.astral.sh/uv/) for environment and dependency
    management.

## Installation

### 1. Clone the repository

``` bash
git clone https://github.com/brahimazreg/Project-06-Arabic-English-RAG.git
cd Project-06-Arabic-English-RAG
```

### 2. Create and activate a virtual environment

Using uv:

``` bash
uv sync
```

If you prefer to activate the environment manually:

**Windows PowerShell**

``` powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux**

``` bash
source .venv/bin/activate
```

If the dependencies are not already declared in the project, add the
application packages:

``` bash
uv add fastapi "uvicorn[standard]" streamlit requests
```

### 3. Configure API keys

Create a `.env` file in the project root and add the environment
variable names expected by your project configuration.

For example:

``` env
COHERE_API_KEY=your_cohere_api_key
GROQ_API_KEY=your_groq_api_key
```

Make sure the variable names match those read by `config.py` and your
source modules.

**Security:** Never commit `.env` or expose API keys in source code,
screenshots, logs, or GitHub. Keep `.env` in `.gitignore`. For
deployment, configure secrets through the hosting platform's
environment-variable or secrets settings.

### 4. Prepare the document database

Place the documents you want to index in the appropriate data directory
and run the project's ingestion workflow.

The ingestion and vector-store implementation is located in:

-   `src/ingestion.py`
-   `src/splitters.py`
-   `src/embeddings.py`
-   `src/vector_store.py`

Follow the workflow implemented by the project entry point and
configuration. Ensure the ChromaDB collection has been created and
populated before starting the application.

## Run the Application Locally

Run the backend and frontend in **two separate terminals** from the
project root.

### 1. Start FastAPI

``` bash
uv run uvicorn app.api:app --reload
```

The API is available at:

-   API root: http://127.0.0.1:8000/
-   Interactive API documentation: http://127.0.0.1:8000/docs

Available endpoints:

  Method   Endpoint    Purpose
  -------- ----------- -------------------------------------
  GET      `/`         API welcome message
  GET      `/health`   Health check
  POST     `/ask`      Submit a question to the RAG system

Example request:

``` json
{
  "question": "What are the benefits of artificial intelligence in education?"
}
```

Example response shape:

``` json
{
  "question": "What are the benefits of artificial intelligence in education?",
  "answer": "The answer generated from the retrieved document content..."
}
```

The exact answer depends on the indexed documents and the model
response.

### 2. Start Streamlit

In a second terminal:

``` bash
uv run streamlit run app/streamlit_app.py
```

Streamlit will display the local application URL in the terminal,
usually:

http://localhost:8501

The frontend sends questions to the FastAPI `/ask` endpoint.

### 3. Configure the backend URL

The Streamlit app reads the backend endpoint from the `API_URL`
environment variable. If it is not set, the local default is:

``` text
http://127.0.0.1:8000/ask
```

For a different backend address, set `API_URL` before starting
Streamlit.

**Windows PowerShell:**

``` powershell
$env:API_URL = "http://127.0.0.1:8000/ask"
uv run streamlit run app/streamlit_app.py
```

**macOS / Linux:**

``` bash
export API_URL="http://127.0.0.1:8000/ask"
uv run streamlit run app/streamlit_app.py
```

For deployment, set `API_URL` to the public FastAPI endpoint ending in
`/ask`.

## Testing

The prototype has been manually tested with:

  -----------------------------------------------------------------------
  Test                    Expected behavior       Status
  ----------------------- ----------------------- -----------------------
  English question        Answer generated in     Passed
                          English                 

  Arabic question         Answer generated in     Passed
                          Arabic                  

  Cross-language          Relevant content        Passed
  retrieval               retrieved across        
                          languages               

  Question about an       Answer grounded in      Passed
  indexed topic           document content        

  Out-of-domain question  System indicates when   Passed
                          the documents do not    
                          contain the answer      

  FastAPI `/ask` endpoint Successful JSON         Passed
                          response for valid      
                          questions               

  Streamlit-to-FastAPI    Frontend displays the   Passed
  integration             backend answer          
  -----------------------------------------------------------------------

These are manual prototype test results, not a claim of comprehensive
automated test coverage.

## Important Notes and Limitations

-   Answer quality depends on the content, quality, and coverage of the
    indexed documents.
-   Repeated or near-duplicate content across files can influence
    retrieval ranking.
-   Similarity thresholds, duplicate detection, and retrieval evaluation
    can be improved.
-   Source references identify retrieved documents; they do not by
    themselves guarantee that every generated statement is correct.
-   The current application uses a local ChromaDB store. Local
    filesystem storage may not persist on some hosting platforms.
-   A production deployment needs persistent vector storage or a hosted
    vector database, plus a reliable document-ingestion process.
-   The current prototype is designed for question answering over the
    documents already indexed. A public document-upload workflow is not
    implied by the current chat interface.

## Deployment Considerations

The backend and frontend can be deployed as separate services from this
repository:

1.  Deploy FastAPI using `app.api:app` as the application module.
2.  Deploy Streamlit using `app/streamlit_app.py` as the application
    file.
3.  Configure the Streamlit service's `API_URL` to point to the deployed
    FastAPI `/ask` endpoint.
4.  Configure Groq and Cohere credentials as secrets or environment
    variables on the relevant service.
5.  Provide persistent storage for ChromaDB, or migrate to a suitable
    hosted vector database.
6.  Verify that the deployed backend can access the vector database and
    required documents.

Example FastAPI start command for a hosting platform that supplies a
`PORT` environment variable:

``` bash
uvicorn app.api:app --host 0.0.0.0 --port $PORT
```

Example Streamlit start command:

``` bash
streamlit run app/streamlit_app.py --server.address 0.0.0.0 --server.port $PORT
```

The exact configuration depends on the selected hosting provider. No
public deployment URL is listed until the application has been deployed
and verified.

## Future Improvements

-   Add document upload and indexing through the web interface.
-   Display retrieved source filenames in a dedicated frontend section.
-   Add automated tests for ingestion, retrieval, generation, and API
    behavior.
-   Improve duplicate detection and retrieval filtering.
-   Evaluate retrieval quality with a bilingual test dataset.
-   Add conversation-level controls and more robust error reporting.
-   Deploy with persistent vector storage.
-   Add application screenshots and a verified public demo link.

## License

This project is distributed under the MIT License. See
[LICENSE](LICENSE) for details.

## Author

**Brahim Azreg**

GitHub: [@brahimazreg](https://github.com/brahimazreg)

Project repository:
[Project-06-Arabic-English-RAG](https://github.com/brahimazreg/Project-06-Arabic-English-RAG)
