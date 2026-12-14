# 12 — RAG & Vector Databases (10 chapters)

## Architecture

```
User Query → Embedding → Vector Search → Retrieved Docs → LLM → Answer
```

## Key Components

| Component | Tool | Purpose |
|-----------|------|---------|
| Embedding Model | `text-embedding-3-small` | Convert text to vectors |
| Vector Database | Qdrant / Chroma | Store & search vectors |
| Chunking | RecursiveCharacterTextSplitter | Split docs into chunks |
| Reranking | Cohere Rerank | Re-rank retrieved docs |

## Practice

```python
practice/basic-rag.py        # Complete RAG pipeline
practice/chunking.py         # Compare chunk strategies
practice/vector-store.py     # Setup Qdrant/Chroma
practice/advanced-rag.py     # HyDE, RAPTOR, multi-query
```

## Basic RAG

```python
from langchain_community.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings

embeddings = OpenAIEmbeddings()
db = Chroma.from_documents(docs, embeddings)
retriever = db.as_retriever()
results = retriever.get_relevant_documents("What is RAG?")
```
