"""Configuration — all settings loaded from .env."""

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # Bland.ai
    BLAND_API_KEY: str = ""
    BLAND_BASE_URL: str = "https://api.bland.ai/v1"
    BLAND_WEBHOOK_SECRET: str = ""

    # OpenAI
    OPENAI_API_KEY: str = ""
    OPENAI_MODEL: str = "gpt-4o"

    # LLM provider: "openai" | "ollama" | "auto" (auto = ollama if reachable else openai)
    LLM_PROVIDER: str = "auto"

    # Ollama (self-hosted, free)
    OLLAMA_BASE_URL: str = "http://127.0.0.1:11434"
    OLLAMA_MODEL: str = "llama3.1:8b"
    OLLAMA_EMBED_MODEL: str = "nomic-embed-text"
    OLLAMA_TIMEOUT: float = 60.0

    # Speech-to-Text (faster-whisper, self-hosted)
    STT_ENGINE: str = "faster-whisper"  # faster-whisper | openai | mock
    WHISPER_MODEL: str = "small"        # tiny | base | small | medium | large-v3
    WHISPER_DEVICE: str = "auto"        # auto | cpu | cuda
    WHISPER_COMPUTE_TYPE: str = "auto"  # auto | int8 | float32 | float16
    WHISPER_LANGUAGE: str = ""          # leave blank to auto-detect (e.g. "hi" for Hindi)

    # Text-to-Speech (Piper, self-hosted)
    TTS_ENGINE: str = "piper"           # piper | edge | mock
    PIPER_VOICE_MODEL: str = "en_US-lessac-medium"
    PIPER_VOICE_CONFIG: str = ""        # path to .onnx.json if bundled separately
    PIPER_VOICE_DIR: str = "models/piper"

    # Server
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    DEBUG: bool = True

    # MySQL
    MYSQL_HOST: str = "127.0.0.1"
    MYSQL_PORT: int = 3306
    MYSQL_USER: str = "root"
    MYSQL_PASSWORD: str = "admin"
    MYSQL_DB: str = "ai_telecalling"

    # Business
    COMPANY_NAME: str = "AI Academy"
    COMPANY_PHONE: str = "+919876543210"

    # Budget
    DAILY_BUDGET_LIMIT: float = 20.00
    MONTHLY_BUDGET_LIMIT: float = 500.00

    # Calls
    MAX_CALL_DURATION: int = 300
    MIN_VOICEMAIL_DURATION: int = 5
    DEFAULT_LANGUAGE: str = "en"

    # Recordings
    RECORDINGS_DIR: str = "recordings"

    # Cost Optimization
    USE_CHEAP_MODEL_FOR_SIMPLE_AGENTS: bool = True

    # Currency display — costs are stored in USD (provider pricing); we show INR.
    USD_TO_INR: float = 84.0

    model_config = {"env_file": ".env", "env_file_encoding": "utf-8"}


settings = Settings()
