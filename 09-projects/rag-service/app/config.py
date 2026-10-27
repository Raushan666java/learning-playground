"""Runtime configuration.

All settings can be overridden with RAG_* environment variables or a .env file.
The defaults are chosen so the service runs fully offline with no API key.
"""

from __future__ import annotations

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_prefix="RAG_",
        extra="ignore",
    )

    # --- embeddings ---
    embedding_provider: str = "hashing"          # "hashing" (offline) | "openai"
    embedding_dim: int = 512
    openai_api_key: str | None = None
    openai_model: str = "gpt-4o-mini"
    embedding_model: str = "text-embedding-3-small"

    # --- chunking ---
    chunk_size: int = 800
    chunk_overlap: int = 120

    # --- retrieval ---
    top_k: int = 5
    candidates: int = 20          # stage-1 recall before reranking
    rrf_k: int = 60               # reciprocal rank fusion constant
    rerank_weight: float = 0.4    # weight of lexical coverage in reranker

    # --- generation ---
    answerer: str = "extractive"  # "extractive" (offline) | "openai"
    max_context_chunks: int = 4

    # --- storage ---
    data_dir: str = "data/index"

    # --- security ---
    api_key: str | None = None    # if set, every /query and /documents call needs X-API-Key


settings = Settings()
