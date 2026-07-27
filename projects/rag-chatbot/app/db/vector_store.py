from typing import Optional

from langchain_chroma import Chroma
from langchain_core.vectorstores import VectorStore
from langchain_core.embeddings import Embeddings
from pydantic_settings import BaseSettings


class VectorStoreSettings(BaseSettings):
    chroma_host: str = "localhost"
    chroma_port: int = 8000
    chroma_collection: str = "customer_support_kb"
    chroma_persist_dir: str = "./chroma_data"

    model_config = {"env_file": ".env", "extra": "ignore"}


_settings = VectorStoreSettings()

_vector_store: Optional[Chroma] = None


def get_vector_store(embeddings: Embeddings) -> Chroma:
    global _vector_store

    if _vector_store is not None:
        return _vector_store

    try:
        _vector_store = Chroma(
            collection_name=_settings.chroma_collection,
            embedding_function=embeddings,
            client_creator=lambda: __import__("chromadb").Client(
                host=_settings.chroma_host,
                port=_settings.chroma_port,
            ),
        )
    except Exception:
        _vector_store = Chroma(
            collection_name=_settings.chroma_collection,
            embedding_function=embeddings,
            persist_directory=_settings.chroma_persist_dir,
        )

    return _vector_store