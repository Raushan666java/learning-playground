# AI Meeting Assistant

Upload meeting audio, get transcripts, AI summaries, action items, and email drafts — powered by Whisper + LLM.

## Architecture

```mermaid
flowchart TD
    User[User]
    API[FastAPI]
    STT[Speech-to-Text - Whisper]
    LLM[OpenAI GPT]
    Email[Email Service]

    User -->|Upload audio| API
    API -->|Transcribe| STT
    STT -->|Transcript| API
    API -->|Summarize| LLM
    LLM -->|Summary + Actions| API
    API -->|Generate email| Email
    Email -->|Email draft| API
    API -->|JSON responses| User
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

### Meetings

| Method | Path | Description |
|--------|------|-------------|
| POST | `/api/v1/meetings/upload` | Upload audio file |
| POST | `/api/v1/meetings/transcribe/{id}` | Transcribe meeting audio |
| POST | `/api/v1/meetings/summarize/{id}` | Summarize transcript |
| POST | `/api/v1/meetings/email-draft` | Generate email draft |
| GET | `/api/v1/meetings/` | List all meetings |
| GET | `/api/v1/meetings/{id}` | Get meeting info |
| GET | `/api/v1/meetings/{id}/transcript` | Get transcript |
| GET | `/api/v1/meetings/{id}/summary` | Get summary |
| DELETE | `/api/v1/meetings/{id}` | Delete a meeting |
| GET | `/health` | Health check |

## Usage

### Upload audio

```bash
curl -X POST http://localhost:8000/api/v1/meetings/upload \
  -F "file=@meeting.mp3"
```

### Transcribe

```bash
curl -X POST http://localhost:8000/api/v1/meetings/transcribe/<meeting_id>
```

### Summarize

```bash
curl -X POST "http://localhost:8000/api/v1/meetings/summarize/<meeting_id>" \
  -F "attendees=Alice Smith, Bob Jones"
```

### Generate email draft

```bash
curl -X POST http://localhost:8000/api/v1/meetings/email-draft \
  -H "Content-Type: application/json" \
  -d '{"meeting_id": "<id>", "recipients": ["team@example.com"], "tone": "professional"}'
```

## Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `OPENAI_API_KEY` | — | OpenAI API key |
| `LLM_MODEL` | `gpt-4o-mini` | Model for summarization & email |
| `WHISPER_MODEL` | `whisper-1` | OpenAI Whisper model |
| `USE_LOCAL_WHISPER` | `false` | Use faster-whisper locally |
| `LOCAL_WHISPER_MODEL` | `base` | Local model size |
| `WHISPER_DEVICE` | `cpu` | Device for local whisper |
| `CORS_ORIGINS` | `*` | CORS allowed origins |
