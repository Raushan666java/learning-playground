import os

from langchain_core.language_models import BaseChatModel
from langchain_openai import ChatOpenAI
from pydantic_settings import BaseSettings


class LLMSettings(BaseSettings):
    llm_provider: str = "openai"
    openai_api_key: str = ""
    openai_model: str = "gpt-4o-mini"
    google_api_key: str = ""
    google_model: str = "gemini-1.5-flash"

    model_config = {"env_file": ".env", "extra": "ignore"}


_settings = LLMSettings()


def get_llm() -> BaseChatModel:
    provider = _settings.llm_provider.lower()

    if provider == "openai":
        api_key = _settings.openai_api_key or os.getenv("OPENAI_API_KEY", "")
        if not api_key:
            raise ValueError("OPENAI_API_KEY is required when using OpenAI")
        return ChatOpenAI(
            model=_settings.openai_model,
            temperature=0.3,
            max_tokens=1024,
            api_key=api_key,
        )

    if provider == "google":
        api_key = _settings.google_api_key or os.getenv("GOOGLE_API_KEY", "")
        if not api_key:
            raise ValueError("GOOGLE_API_KEY is required when using Gemini")
        from langchain_google_genai import ChatGoogleGenerativeAI

        return ChatGoogleGenerativeAI(
            model=_settings.google_model,
            temperature=0.3,
            max_tokens=1024,
            google_api_key=api_key,
        )

    raise ValueError(f"Unsupported LLM provider: {provider}")