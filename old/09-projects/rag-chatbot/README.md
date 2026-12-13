# AI Customer Support Chatbot

A production-ready RAG (Retrieval-Augmented Generation) chatbot built with FastAPI, LangChain, ChromaDB, and Redis. Supports PDF ingestion, configurable LLM providers (OpenAI / Gemini), JWT authentication, and conversation history.

## Architecture

```mermaid
flowchart TD
    Client[Client / Frontend] -->|HTTP| FastAPI[FastAPI App]
    FastAPI -->|Auth| JWT[JWT Middleware]
    FastAPI -->|POST /upload| Doc[Document Pipeline]
    FastAPI -->|POST /chat| RAG[RAG Pipeline]
    FastAPI -->|GET /history| Redis[Redis Cache]

    subgraph Document Pipeline
        Doc --> PDF[PyPDF Reader]
        PDF --> Chunk[RecursiveCharacterTextSplitter<br/>chunk_size=1000, overlap=200]
        Chunk --> Embed[Embedding Model]
        Embed --> ChromaDB[(ChromaDB<br/>Vector Store)]
    end

    subgraph RAG Pipeline
        RAG --> Retrieve[VectorStoreRetriever<br/>top_k=4]
        Retrieve --> Context[Build Context]
        Context --> LLM[LLM<br/>OpenAI / Gemini]
        LLM --> Response[Formatted Answer]
        Response --> Redis
    end

    subgraph Infrastructure
        Redis[(Redis<br/>Session History<br/>TTL=1hr)]
        ChromaDB
    end

    style Client fill:#f9f,stroke:#333,stroke-width:2px
    style FastAPI fill:#6cf,stroke:#333,stroke-width:2px
    style ChromaDB fill:#fc3,stroke:#333,stroke-width:2px
    style Redis fill:#f96,stroke:#333,stroke-width:2px
```

```
┌─────────────┐     ┌──────────────┐     ┌──────────────┐
│   Client    │────▶│  FastAPI App │────▶│  ChromaDB    │
└─────────────┘     │  (Port 8000) │     │  (Port 8001) │
                    └──────────────┘     └──────────────┘
                           │
                           ▼
                    ┌──────────────┐
                    │    Redis     │
                    │  (Port 6379) │
                    └──────────────┘
```

## Setup

### Prerequisites

- Python 3.11+
- Docker & Docker Compose (for containerized deployment)

### Local Development

```bash
# Clone and enter directory
cd projects/rag-chatbot

# Create virtual environment
python -m venv venv
source venv/bin/activate   # Linux/Mac
.\venv\Scripts\activate    # Windows

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with your API keys

# Run the app
uvicorn app.main:app --reload
```

### Docker Deployment

```bash
docker compose up --build
```

Services start on:
- App: http://localhost:8000
- ChromaDB: http://localhost:8001
- Redis: localhost:6379

## API Documentation

Interactive docs available at **http://localhost:8000/docs** (Swagger UI) or **http://localhost:8000/redoc**.

### Authentication

All protected endpoints require a Bearer token.

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/token` | POST | Obtain JWT token |

**Default credentials:**
- `admin` / `admin123`
- `agent` / `agent123`

#### POST /token

```json
// Request
{ "username": "admin", "password": "admin123" }

// Response
{ "access_token": "eyJhbGci...", "token_type": "bearer" }
```

### Chat

| Endpoint | Method | Auth | Description |
|----------|--------|------|-------------|
| `/chat` | POST | Required | Ask a question |

#### POST /chat

```json
// Request
{
  "query": "How do I reset my password?",
  "session_id": "user-session-123",
  "top_k": 4
}

// Response
{
  "answer": "To reset your password, go to Settings > Security > Change Password...",
  "sources": ["user-guide.pdf#page=12"],
  "session_id": "user-session-123",
  "source_documents": [
    {
      "filename": "user-guide.pdf",
      "page": 12,
      "text_snippet": "Password reset: navigate to Settings...",
      "score": 0.92
    }
  ]
}
```

### Documents

| Endpoint | Method | Auth | Description |
|----------|--------|------|-------------|
| `/upload` | POST | Required | Upload a PDF |

#### POST /upload

Upload a PDF file as `multipart/form-data`:

```json
// Response
{
  "message": "Successfully indexed user-guide.pdf",
  "filename": "user-guide.pdf",
  "chunks_created": 47,
  "document_id": "a1b2c3d4-..."
}
```

### History

| Endpoint | Method | Auth | Description |
|----------|--------|------|-------------|
| `/history/{session_id}` | GET | Required | Get conversation history |

#### GET /history/{session_id}

```json
// Response
{
  "session_id": "user-session-123",
  "messages": [
    { "role": "user", "content": "How do I reset my password?", "timestamp": 1712345678.0 },
    { "role": "assistant", "content": "To reset your password...", "timestamp": 1712345678.0 }
  ]
}
```

### Health

| Endpoint | Method | Auth | Description |
|----------|--------|------|-------------|
| `/health` | GET | No | Service health check |

## Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `LLM_PROVIDER` | `openai` | LLM provider (`openai` or `google`) |
| `OPENAI_API_KEY` | — | OpenAI API key |
| `OPENAI_MODEL` | `gpt-4o-mini` | OpenAI model name |
| `GOOGLE_API_KEY` | — | Google Gemini API key |
| `GOOGLE_MODEL` | `gemini-1.5-flash` | Gemini model name |
| `EMBEDDING_PROVIDER` | `openai` | Embedding provider (`openai` or `huggingface`) |
| `EMBEDDING_MODEL` | `text-embedding-3-small` | Embedding model |
| `CHROMA_HOST` | `localhost` | ChromaDB host |
| `CHROMA_PORT` | `8000` | ChromaDB port |
| `REDIS_HOST` | `localhost` | Redis host |
| `REDIS_PORT` | `6379` | Redis port |
| `REDIS_TTL_SECONDS` | `3600` | Session TTL in seconds |
| `JWT_SECRET_KEY` | `change-me...` | JWT signing secret |
| `JWT_EXPIRATION_MINUTES` | `60` | Token expiry |

## Project Structure

```
projects/rag-chatbot/
├── app/
│   ├── main.py              # FastAPI entry point
│   ├── routes/
│   │   ├── chat.py          # Chat endpoint
│   │   └── documents.py     # PDF upload & history
│   ├── services/
│   │   ├── embedding.py     # Embedding model factory
│   │   ├── rag.py           # RAG pipeline & chunking
│   │   └── llm.py           # LLM client factory
│   ├── models/
│   │   └── schemas.py       # Pydantic request/response models
│   ├── db/
│   │   └── vector_store.py  # ChromaDB client
│   └── auth/
│       └── jwt.py           # JWT auth & password hashing
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .env.example
└── README.md
```

## Screenshots

> *(Add screenshots here)*
>
> - Swagger UI: `http://localhost:8000/docs`
> - Chat flow demo
> - PDF upload result
> - Docker containers running (`docker ps`)

## License

MIT