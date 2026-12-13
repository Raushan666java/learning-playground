# Document Intelligence

Upload documents (PDF, DOCX, PPT, TXT), ask questions, and get summaries with citations powered by LLM + vector search.

## Architecture

```mermaid
flowchart TD
    Client[Client / API Consumer]
    API[FastAPI]
    Parser[Document Parser]
    Chunker[Text Chunker]
    Embedder[Embedding Service]
    Chroma[(ChromaDB)]
    LLM[OpenAI GPT]

    Client -->|Upload / Ask / Summarize| API
    API -->|Parse file| Parser
    Parser -->|Raw text| Chunker
    Chunker -->|Chunks| Embedder
    Embedder -->|Store vectors| Chroma
    API -->|Search query| Embedder
    Embedder -->|Retrieve chunks| Chroma
    Embedder -->|Context + question| LLM
    LLM -->|Answer + citations| API
    API -->|JSON response| Client
```

## Setup

```bash
cp .env.example .env
# Edit .env with your OPENAI_API_KEY

docker compose up --build
```

Or without Docker:

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## API Endpoints

| Method | Path | Description |
|--------|------|-------------|
| POST | `/api/v1/documents/upload` | Upload and index a document |
| POST | `/api/v1/documents/ask` | Ask a question with citations |
| POST | `/api/v1/documents/summarize` | Summarize a document |
| GET | `/api/v1/documents/` | List all documents |
| GET | `/api/v1/documents/{id}` | Get document details |
| DELETE | `/api/v1/documents/{id}` | Delete a document |
| GET | `/health` | Health check |

## Usage

### Upload a document

```bash
curl -X POST http://localhost:8000/api/v1/documents/upload \
  -F "file=@report.pdf" \
  -F "chunk_size=1000" \
  -F "chunk_overlap=200"
```

### Ask a question

```bash
curl -X POST http://localhost:8000/api/v1/documents/ask \
  -H "Content-Type: application/json" \
  -d '{"document_id": "<id>", "question": "What are the key findings?"}'
```

### Summarize

```bash
curl -X POST http://localhost:8000/api/v1/documents/summarize \
  -H "Content-Type: application/json" \
  -d '{"document_id": "<id>", "max_length": 500}'
```

## Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `OPENAI_API_KEY` | — | OpenAI API key |
| `LLM_MODEL` | `gpt-4o-mini` | Model for QA & summarization |
| `EMBEDDING_MODEL` | `text-embedding-3-small` | Model for embeddings |
| `CHROMA_PERSIST_DIR` | `./chroma_data` | ChromaDB persistence directory |
| `CORS_ORIGINS` | `*` | CORS allowed origins |
