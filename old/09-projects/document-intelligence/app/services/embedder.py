import os
import uuid
from typing import List, Dict, Any, Optional, Tuple
from datetime import datetime

import numpy as np

from app.models.schemas import Citation


class EmbeddingService:
    def __init__(self, collection_name: str = "documents"):
        self.collection_name = collection_name
        self.api_key = os.getenv("OPENAI_API_KEY", "")
        self.model = os.getenv("EMBEDDING_MODEL", "text-embedding-3-small")
        self._chroma_client = None
        self._collection = None

    @property
    def chroma_client(self):
        if self._chroma_client is None:
            try:
                import chromadb
                persist_dir = os.getenv("CHROMA_PERSIST_DIR", "./chroma_data")
                self._chroma_client = chromadb.PersistentClient(path=persist_dir)
            except ImportError:
                raise ImportError("chromadb is required. Install with: pip install chromadb")
        return self._chroma_client

    @property
    def collection(self):
        if self._collection is None:
            try:
                self._collection = self.chroma_client.get_or_create_collection(
                    name=self.collection_name,
                    metadata={"hnsw:space": "cosine"},
                )
            except Exception as e:
                raise RuntimeError(f"Failed to get/create ChromaDB collection: {e}")
        return self._collection

    def _get_embeddings(self, texts: List[str]) -> List[List[float]]:
        try:
            from openai import OpenAI
        except ImportError:
            raise ImportError("openai is required. Install with: pip install openai")

        client = OpenAI(api_key=self.api_key)
        response = client.embeddings.create(input=texts, model=self.model)
        return [item.embedding for item in response.data]

    def index_document(self, document_id: str, filename: str, chunks: List[str], metadata: Optional[Dict[str, Any]] = None) -> int:
        if not chunks:
            return 0

        ids = [f"{document_id}:chunk:{i}" for i in range(len(chunks))]
        metadatas = []
        for i, chunk in enumerate(chunks):
            m = {
                "document_id": document_id,
                "filename": filename,
                "chunk_index": i,
                "created_at": datetime.utcnow().isoformat(),
            }
            if metadata:
                m.update(metadata)
            metadatas.append(m)

        embeddings = self._get_embeddings(chunks)

        self.collection.add(
            ids=ids,
            embeddings=embeddings,
            documents=chunks,
            metadatas=metadatas,
        )
        return len(chunks)

    def search(self, query: str, document_id: Optional[str] = None, top_k: int = 5) -> List[Citation]:
        query_embedding = self._get_embeddings([query])[0]

        where_filter = {"document_id": document_id} if document_id else None

        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=top_k,
            where=where_filter,
            include=["documents", "metadatas", "distances"],
        )

        citations = []
        if results["ids"] and results["ids"][0]:
            for i, doc_id in enumerate(results["ids"][0]):
                doc_text = results["documents"][0][i] if results["documents"] else ""
                metadata = results["metadatas"][0][i] if results["metadatas"] else {}
                distance = results["distances"][0][i] if results["distances"] else 0.0
                score = float(1.0 - distance)

                citations.append(Citation(
                    chunk_id=doc_id,
                    text=doc_text[:500],
                    page_number=metadata.get("page_number"),
                    score=round(score, 4),
                ))

        return citations

    def get_document_chunks(self, document_id: str) -> List[Dict[str, Any]]:
        results = self.collection.get(
            where={"document_id": document_id},
            include=["documents", "metadatas"],
        )
        chunks = []
        if results["ids"]:
            for i, doc_id in enumerate(results["ids"]):
                chunks.append({
                    "id": doc_id,
                    "text": results["documents"][i] if results["documents"] else "",
                    "metadata": results["metadatas"][i] if results["metadatas"] else {},
                })
        return chunks

    def delete_document(self, document_id: str) -> int:
        results = self.collection.get(where={"document_id": document_id})
        if results["ids"]:
            self.collection.delete(ids=results["ids"])
            return len(results["ids"])
        return 0

    def list_documents(self) -> List[Dict[str, Any]]:
        results = self.collection.get(include=["metadatas"])
        seen = {}
        if results["metadatas"]:
            for m in results["metadatas"]:
                did = m.get("document_id")
                if did and did not in seen:
                    seen[did] = {
                        "document_id": did,
                        "filename": m.get("filename", "unknown"),
                        "created_at": m.get("created_at", ""),
                    }
        return list(seen.values())

    def get_full_text(self, document_id: str) -> str:
        chunks = self.get_document_chunks(document_id)
        chunks_sorted = sorted(chunks, key=lambda c: c["metadata"].get("chunk_index", 0))
        return "\n\n".join([c["text"] for c in chunks_sorted])
