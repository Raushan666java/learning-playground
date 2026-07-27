import os
from typing import Protocol

from langchain_openai import OpenAIEmbeddings
from langchain_core.embeddings import Embeddings
from pydantic_settings import BaseSettings


class EmbeddingSettings(BaseSettings):
    embedding_provider: str = "openai"
    openai_api_key: str = ""
    embedding_model: str = "text-embedding-3-small"
    huggingface_api_key: str = ""
    huggingface_embedding_model: str = "sentence-transformers/all-MiniLM-L6-v2"

    model_config = {"env_file": ".env", "extra": "ignore"}


_settings = EmbeddingSettings()


def get_embedding_model() -> Embeddings:
    provider = _settings.embedding_provider.lower()

    if provider == "openai":
        api_key = _settings.openai_api_key or os.getenv("OPENAI_API_KEY", "")
        if not api_key:
            raise ValueError(
                "OPENAI_API_KEY is required when using OpenAI embeddings"
            )
        return OpenAIEmbeddings(
            model=_settings.embedding_model,
            openai_api_key=api_key,
        )

    if provider == "huggingface":
        api_key = _settings.huggingface_api_key or os.getenv("HUGGINGFACE_API_KEY", "")
        from langchain_community.embeddings import HuggingFaceInferenceAPIEmbeddings

        kwargs: dict = {"model_name": _settings.huggingface_embedding_model}
        if api_key:
            kwargs["api_key"] = api_key
        return HuggingFaceInferenceAPIEmbeddings(**kwargs)

    raise ValueError(f"Unsupported embedding provider: {provider}")