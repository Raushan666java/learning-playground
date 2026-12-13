import os
import time
import json
from typing import Optional

from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.chains import create_retrieval_chain
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.vectorstores import VectorStoreRetriever
from langchain.memory import ConversationSummaryBufferMemory
from pydantic_settings import BaseSettings

from app.db.vector_store import get_vector_store
from app.services.embedding import get_embedding_model
from app.services.llm import get_llm


class RAGSettings(BaseSettings):
    chunk_size: int = 1000
    chunk_overlap: int = 200
    redis_host: str = "localhost"
    redis_port: int = 6379
    redis_db: int = 0
    redis_ttl_seconds: int = 3600

    model_config = {"env_file": ".env", "extra": "ignore"}


_settings = RAGSettings()

_SYSTEM_PROMPT = """You are an AI customer support assistant for a technology company.
Use the following context to answer the user's question. If you don't know the answer,
say so honestly. Do not make up information.

Context:
{context}

Conversation History:
{chat_history}

Answer concisely and helpfully."""

_PROMPT = ChatPromptTemplate.from_messages([
    ("system", _SYSTEM_PROMPT),
    ("human", "{input}"),
])

_redis_client: Optional[any] = None


def _get_redis():
    global _redis_client
    if _redis_client is None:
        try:
            import redis
            _redis_client = redis.Redis(
                host=_settings.redis_host,
                port=_settings.redis_port,
                db=_settings.redis_db,
                decode_responses=True,
            )
            _redis_client.ping()
        except Exception:
            _redis_client = None
    return _redis_client


def _get_memory(session_id: str) -> ConversationSummaryBufferMemory:
    return ConversationSummaryBufferMemory(
        llm=get_llm(),
        memory_key="chat_history",
        input_key="input",
        max_token_limit=2000,
        return_messages=True,
    )


def _load_history_from_redis(session_id: str) -> str:
    r = _get_redis()
    if r is None:
        return ""
    try:
        data = r.get(f"session:{session_id}")
        if data:
            return data
    except Exception:
        pass
    return ""


def _save_history_to_redis(session_id: str, history: str):
    r = _get_redis()
    if r is None:
        return
    try:
        r.setex(f"session:{session_id}", _settings.redis_ttl_seconds, history)
    except Exception:
        pass


def process_document(file_bytes: bytes, filename: str) -> list[dict]:
    from pypdf import PdfReader
    import io

    reader = PdfReader(io.BytesIO(file_bytes))
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=_settings.chunk_size,
        chunk_overlap=_settings.chunk_overlap,
        separators=["\n\n", "\n", ". ", " ", ""],
    )

    chunks = []
    for page_num, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""
        page_chunks = text_splitter.split_text(text)
        for chunk_text in page_chunks:
            chunks.append({
                "text": chunk_text,
                "metadata": {
                    "filename": filename,
                    "page": page_num,
                    "source": f"{filename}#page={page_num}",
                },
            })
    return chunks


def index_document(file_bytes: bytes, filename: str) -> int:
    chunks = process_document(file_bytes, filename)
    if not chunks:
        return 0

    texts = [c["text"] for c in chunks]
    metadatas = [c["metadata"] for c in chunks]

    vs = get_vector_store(get_embedding_model())
    vs.add_texts(texts=texts, metadatas=metadatas)
    return len(chunks)


def answer_query(query: str, session_id: str, top_k: int = 4) -> dict:
    vs = get_vector_store(get_embedding_model())
    retriever = VectorStoreRetriever(
        vectorstore=vs,
        search_type="similarity",
        search_kwargs={"k": top_k},
    )

    combine_chain = create_stuff_documents_chain(get_llm(), _PROMPT)
    rag_chain = create_retrieval_chain(retriever, combine_chain)

    chat_history = _load_history_from_redis(session_id)

    result = rag_chain.invoke({
        "input": query,
        "chat_history": chat_history,
    })

    sources = list({
        doc.metadata.get("source", doc.metadata.get("filename", "unknown"))
        for doc in result.get("context", [])
    })

    source_docs = []
    for doc in result.get("context", []):
        source_docs.append({
            "filename": doc.metadata.get("filename", "unknown"),
            "page": doc.metadata.get("page", 0),
            "text_snippet": doc.page_content[:200],
            "score": float(doc.metadata.get("score", 0.0)),
        })

    new_history = f"Human: {query}\nAI: {result['answer']}\n"
    updated_history = (chat_history + "\n" + new_history).strip()
    _save_history_to_redis(session_id, updated_history)

    return {
        "answer": result["answer"],
        "sources": sources,
        "source_documents": source_docs,
        "session_id": session_id,
    }


def get_chat_history(session_id: str) -> list[dict]:
    raw = _load_history_from_redis(session_id)
    if not raw:
        return []

    messages = []
    now = time.time()
    for line in raw.split("\n"):
        line = line.strip()
        if not line:
            continue
        if line.startswith("Human: "):
            messages.append({
                "role": "user",
                "content": line[7:],
                "timestamp": now,
            })
        elif line.startswith("AI: "):
            messages.append({
                "role": "assistant",
                "content": line[4:],
                "timestamp": now,
            })
    return messages