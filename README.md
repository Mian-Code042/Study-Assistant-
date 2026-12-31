# Study Assistant (StudyMind AI)

A local learning prototype for document-based retrieval-augmented generation (RAG). Upload a PDF, ask questions about it, generate multiple-choice questions and flashcards, and review interaction history.

## Architecture

- **FastAPI** provides the document and study endpoints.
- **Streamlit** supplies the interactive interface and calls the local API.
- **LangChain**, Hugging Face sentence embeddings and FAISS retrieve relevant PDF passages.
- **Groq** provides the LLM used by the current `rag.py`.
- The project also includes a database module for document and interaction history.

## Getting started

Clone this repository and open a terminal in its directory.

```bash
python -m venv venv
```

Activate the environment:

- Windows PowerShell: `.\venv\Scripts\Activate.ps1`
- macOS/Linux: `source venv/bin/activate`

Install dependencies. The current code imports `langchain_groq`, while the existing requirements file still lists an older Google integration, so install the Groq package explicitly.

```bash
python -m pip install -r requirements.txt
python -m pip install langchain-groq requests
```

Create a local `.env` file:

```dotenv
GROQ_API_KEY=your_groq_api_key_here
```

Use your own provider credentials and review the provider's usage limits before making requests. Never commit your `.env` file. The first run may download the embedding model.

### Start both services

In terminal 1 (with the virtual environment activated):

```bash
uvicorn main:app --reload
```

In terminal 2 (activate the same environment first):

```bash
streamlit run app.py
```

Open the Streamlit URL shown in the terminal. FastAPI's interactive API documentation is available at http://localhost:8000/docs.

## API overview

| Method | Endpoint | Purpose |
| --- | --- | --- |
| POST | `/upload` | Upload and index a PDF |
| POST | `/ask` | Ask a question about the document |
| POST | `/mcqs` | Generate multiple-choice questions |
| POST | `/flashcards` | Generate flashcards |
| GET | `/history` | Retrieve stored interactions |

## Manual smoke test

1. Run both services as described above.
2. Upload a small, non-sensitive PDF in the UI.
3. Ask a question that the PDF answers, then try one outside its scope.
4. Try the MCQ and flashcard features and review history.
5. Check the API and Streamlit logs for errors.

These are manual testing steps, not a claim that an automated suite has passed.

## Status and limitations

This repository is a local educational prototype, not a production multi-user service. Keep it on localhost; do not expose it publicly or use confidential documents. Retrieved text may be sent to the configured LLM provider. Before any public deployment, implement file validation, per-user isolation, access control, safe index persistence, error handling and automated tests. The model API and dependencies may change; confirm compatibility when installing.

## Project layout

- `main.py` — API server
- `app.py` — Streamlit frontend
- `rag.py` — document retrieval and generation
- `database.py` — persistence
- `requirements.txt` — dependency list
- `uploads/` and `vectorstore/` — local generated artifacts; ignored by Git
