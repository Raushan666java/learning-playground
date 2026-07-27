# Resume Screening AI

AI-powered resume parsing, ATS scoring, and skill gap analysis built with FastAPI.

```mermaid
graph TB
    subgraph "Client"
        A[Upload Resume<br/>PDF / DOCX / TXT]
        B[Optional: Job Description]
    end

    subgraph "API Layer FastAPI"
        C["POST /api/v1/analyze"]
        D["POST /api/v1/analyze/text"]
        E["POST /api/v1/upload"]
    end

    subgraph "Services"
        F["OCR Service<br/>pdfplumber / python-docx"]
        G["Parser<br/>spaCy NER + Regex"]
        H["Matcher<br/>ATS Score Engine"]
        I["LLM Service<br/>OpenAI / Gemini"]
    end

    subgraph "Output"
        J[Structured Resume Data]
        K[ATS Score 0-100]
        L[Skill Gap Analysis]
        M[Suggestions & Strengths]
    end

    A --> C
    B --> C
    A --> D
    B --> D
    A --> E
    C --> F
    C --> G
    C --> H
    C --> I
    D --> G
    D --> H
    D --> I
    F --> G
    G --> H
    I --> H
    H --> J
    H --> K
    H --> L
    I --> M
    H --> M
```

## Features

- **PDF / DOCX / TXT Parsing** — Extract text from resumes using pdfplumber and python-docx
- **OCR Fallback** — pytesseract integration for scanned/image-based PDFs
- **Skills Extraction** — Keyword-based detection across 200+ skills (languages, frameworks, tools, databases, cloud, soft skills)
- **LLM-Enhanced Analysis** — Optional OpenAI/Gemini integration for deeper skill extraction and ATS scoring
- **ATS Scoring** — Multi-dimensional score (0-100) across skills match, experience, education, keyword density, and format
- **Skill Gap Analysis** — Identify missing required skills against a job description
- **Improvement Suggestions** — Actionable recommendations to improve resume quality

## Tech Stack

| Component | Technology |
|-----------|-----------|
| API Framework | FastAPI + Uvicorn |
| PDF Parsing | pdfplumber |
| DOCX Parsing | python-docx |
| OCR | pytesseract (Tesseract) |
| NER / NLP | spaCy (en_core_web_sm) |
| LLM | OpenAI GPT-4o-mini / Gemini |
| Validation | Pydantic v2 |
| Container | Docker + Docker Compose |

## Project Structure

```
resume-screener/
├── app/
│   ├── __init__.py          # FastAPI app factory
│   ├── main.py              # Entry point
│   ├── routes/
│   │   ├── __init__.py
│   │   └── resume.py        # Upload + analyze endpoints
│   ├── services/
│   │   ├── __init__.py
│   │   ├── ocr.py           # PDF/DOCX/TXT text extraction
│   │   ├── parser.py        # Skills, experience, education extraction
│   │   ├── matcher.py       # ATS scoring and JD matching
│   │   └── llm.py           # LLM-enhanced analysis
│   └── models/
│       ├── __init__.py
│       └── schemas.py       # Pydantic models
├── uploads/                 # Uploaded files (gitignored)
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .env.example
└── README.md
```

## Setup

### Prerequisites

- Python 3.11+
- Tesseract OCR (for scanned PDFs)
- OpenAI or Gemini API key (optional, for LLM features)

### Local Installation

```bash
git clone <repo-url>
cd resume-screener

python -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate   # Windows

pip install -r requirements.txt
python -m spacy download en_core_web_sm

cp .env.example .env
# Edit .env with your API keys

python -m app.main
```

### Docker Deployment

```bash
docker compose build
docker compose up -d
```

The API will be available at `http://localhost:8000`.

## API Documentation

Once running, visit:

- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

### Endpoints

#### `POST /api/v1/upload`

Upload a resume file for storage (no analysis).

| Field | Type | Required |
|-------|------|----------|
| `file` | File (PDF/DOCX/TXT) | Yes |

#### `POST /api/v1/analyze`

Upload and analyze a resume with optional JD matching.

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `file` | File | Yes | Resume file (PDF/DOCX/TXT) |
| `job_title` | string | No | Job title for context |
| `job_company` | string | No | Company name |
| `required_skills` | string | No | Comma-separated required skills |
| `preferred_skills` | string | No | Comma-separated preferred skills |
| `min_experience` | float | No | Minimum years of experience |
| `education_requirement` | string | No | e.g., "Bachelor's in CS" |
| `job_description_text` | string | No | Full JD text |
| `use_llm` | boolean | No | Enable LLM enhancement (default: true) |

#### `POST /api/v1/analyze/text`

Analyze resume from raw text (no file upload needed).

Same parameters as `/analyze` except `file` is replaced with `resume_text` (form field).

#### `GET /api/v1/supported-formats`

Returns list of supported file formats and max file size.

### Example: cURL

```bash
curl -X POST http://localhost:8000/api/v1/analyze \
  -F "file=@resume.pdf" \
  -F "job_title=Senior AI Engineer" \
  -F "required_skills=Python,TensorFlow,Kubernetes,AWS" \
  -F "preferred_skills=LangChain,Docker" \
  -F "min_experience=3" \
  -F "education_requirement=Bachelor's in Computer Science"
```

## ATS Scoring Breakdown

| Component | Weight | Description |
|-----------|--------|-------------|
| Skills Match | 40% | Match between resume skills and JD required/preferred skills |
| Experience Match | 25% | Years of experience vs minimum requirement |
| Education Match | 15% | Education level vs requirement |
| Keyword Density | 10% | Frequency of JD keywords in resume |
| Format Score | 10% | Resume structure completeness (contact, sections, bullets) |

## Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `LLM_PROVIDER` | `openai` | LLM provider (`openai` or `gemini`) |
| `LLM_MODEL` | `gpt-4o-mini` | Model name |
| `OPENAI_API_KEY` | — | OpenAI API key |
| `GEMINI_API_KEY` | — | Google Gemini API key |
| `HOST` | `0.0.0.0` | Server host |
| `PORT` | `8000` | Server port |
| `RELOAD` | `false` | Auto-reload on code changes |
| `LOG_LEVEL` | `info` | Logging level |
| `UPLOAD_DIR` | `uploads` | Upload directory path |

## License

MIT
