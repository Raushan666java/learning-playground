"""
Basic RAG Pipeline — From Scratch
No LangChain — understand every step
"""

import numpy as np
import json

# === 1. Embedding (simulated) ===
class SimpleEmbedder:
    """Simulates embeddings — in production use OpenAI/text-embedding-3-small"""
    
    def embed(self, text: str) -> list[float]:
        # Dummy embedding: length of text + character frequencies
        np.random.seed(hash(text) % 2**32)
        return list(np.random.randn(384).astype(float))

# === 2. Vector Store ===
class VectorStore:
    def __init__(self):
        self.documents = []
        self.embeddings = []
    
    def add(self, doc: str, embedding: list[float]):
        self.documents.append(doc)
        self.embeddings.append(embedding)
    
    def search(self, query_embedding: list[float], k: int = 3) -> list[tuple[str, float]]:
        # Cosine similarity
        query = np.array(query_embedding)
        scores = []
        for i, emb in enumerate(self.embeddings):
            doc_emb = np.array(emb)
            score = np.dot(query, doc_emb) / (np.linalg.norm(query) * np.linalg.norm(doc_emb))
            scores.append((i, score))
        scores.sort(key=lambda x: x[1], reverse=True)
        return [(self.documents[i], s) for i, s in scores[:k]]

# === 3. LLM (simulated) ===
class SimpleLLM:
    def generate(self, prompt: str) -> str:
        # In production: call OpenAI/Claude API
        return f"Based on the context: {prompt[:50]}..."

# === 4. Complete RAG Pipeline ===
class RAGPipeline:
    def __init__(self):
        self.embedder = SimpleEmbedder()
        self.store = VectorStore()
        self.llm = SimpleLLM()
    
    def ingest(self, documents: list[str]):
        for doc in documents:
            emb = self.embedder.embed(doc)
            self.store.add(doc, emb)
    
    def query(self, question: str) -> str:
        q_emb = self.embedder.embed(question)
        results = self.store.search(q_emb, k=2)
        context = "\n".join([doc for doc, _ in results])
        prompt = f"""Context:\n{context}\n\nQuestion: {question}\n\nAnswer based only on the context:"""
        return self.llm.generate(prompt)

# === Test ===
if __name__ == "__main__":
    rag = RAGPipeline()
    
    # Ingest documents
    docs = [
        "RAG stands for Retrieval-Augmented Generation.",
        "It combines vector search with LLM generation.",
        "The process: embed query → search vectors → retrieve docs → generate answer.",
        "Common tools: LangChain, Qdrant, Chroma, OpenAI embeddings.",
        "RAG helps LLMs answer questions about private data without fine-tuning."
    ]
    rag.ingest(docs)
    
    # Query
    answer = rag.query("What is RAG and how does it work?")
    print(f"Answer: {answer}")
    
    # TODO: Replace with real implementations
    # 1. Use sentence-transformers for real embeddings
    # 2. Use Chroma or Qdrant for vector store
    # 3. Use OpenAI/Claude for real LLM
