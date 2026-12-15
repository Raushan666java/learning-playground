# Capstone 02 - Mini RAG Platform

A Retrieval-Augmented Generation (RAG) engine built with **zero third-party dependencies** (Python stdlib only). It implements the full RAG pipeline: document chunking, TF-IDF vectorization with the **hashing trick** (signed feature hashing via MD5), cosine similarity search, top-k retrieval, and a deterministic mock LLM that composes an answer from retrieved passages.

**Placement value**: RAG is the most-asked LLM system design topic in 2024+ interviews (OpenAI, Anthropic, AI startups). This project demonstrates you understand every stage of the pipeline from first principles, not just "LangChain does it".

---

## Requirements (feature list)

- Word-level document chunking with configurable chunk size and overlap
- TF-IDF from scratch:
  - Term frequency `tf(t,d) = 1 + log(count(t,d))`
  - Inverse document frequency `idf(t) = log((N + 1) / (df(t) + 1)) + 1`
  - **Hashing trick**: every token maps to a fixed-dimension vector slot via MD5, with signed hashing for unbiased collisions (no vocabulary dict needed)
- Optional character n-gram mode for subword robustness
- Cosine similarity retrieval over all chunk vectors
- Top-k retrieval with deterministic score ordering
- Mock LLM: template-based answer generator that quotes retrieved passages (no external API)
- CLI demo: index 4 sample documents, ask a question, print retrieved chunks and generated answer
- Unit tests (stdlib `unittest`)

---

## RAG architecture

```mermaid
flowchart TD
    A["Source documents (4 sample docs)"] --> B["chunk_text: word chunks with overlap"]
    B --> C["tokenize (lowercase, alphanumeric)"]
    C --> D["HashVectorizer: MD5 hashing trick, signed TF-IDF"]
    D --> E["Chunk store: text + vector per chunk"]
    F["User question"] --> G["tokenize + TF-IDF vector"]
    G --> H["cosine_similarity scan over all chunks"]
    H --> I["Top-k retrieval (scores sorted descending)"]
    I --> J["Prompt assembly: question + retrieved chunks"]
    J --> K["Mock LLM: template answer generator"]
    K --> L["Final answer (deterministic)"]
```

The retrieval step is a brute-force cosine scan over chunk vectors. That is exactly what vector databases (FAISS, Qdrant, Pinecone) accelerate with ANN indexes; the math you implement here is the same math they run.

---

## Components

| Component | Role in production RAG | Stdlib implementation here |
|---|---|---|
| Chunker | Splits documents into searchable passages | `chunk_text` (word windows with overlap) |
| Embedder | Maps text to a vector space | `HashVectorizer` (hashing trick, no pretrained model) |
| Vector store | Stores embeddings, enables similarity search | In-memory list of chunk vectors |
| Retriever | Finds top-k relevant passages | Cosine similarity scan |
| Augmenter | Builds the LLM prompt from query + passages | Template string assembly |
| LLM | Generates the grounded answer | `MockLLM` (deterministic, template-based) |

In a real system the hashing-trick embedder is replaced by a dense model (e.g. sentence-transformers, OpenAI embeddings) and the in-memory store by a vector database, but the retrieval math and the pipeline shape are identical.

---

## Why the hashing trick

A vocabulary-based TF-IDF model needs a token-to-index dictionary, which grows with your corpus and leaks memory when new tokens arrive. The hashing trick maps every token to a fixed slot:

```
index = int(md5(token)[0:4]) % dim
sign  = +1 if md5(token)[4] is even else -1
```

- Fixed memory: one vector of `dim` floats per chunk, no matter the corpus size
- Signed hashing: collisions cancel on average, keeping the estimator unbiased
- New tokens never break the model (no unknown-word problem)

This is the same idea used by `scikit-learn`'s HashingVectorizer and many production systems. It is a strong interview answer for "how do you handle vocabulary growth at scale".

---

## How to run

Requirements: Python 3.9+ only. No `pip install` needed.

```bash
# Run the CLI demo (indexes 4 sample docs, asks a question, prints retrieval + answer)
python code/mini-rag.py
```

Sample output (abridged):

```
Question: How does gradient descent minimize the loss function?
Top 3 retrieved chunks:
  #1 score=0.4523 [gradient-descent] Gradient descent minimizes a loss function by...
  #2 score=0.1987 [linear-regression] ...gradient descent iteratively updates weights...
Generated answer (mock LLM):
Question: How does gradient descent minimize the loss function?
Retrieved 3 passages (scores [0.4523, 0.1987, 0.1154]).
Summary: the top-ranked passage states: Gradient descent minimizes a loss function by...
```

Try the interactive path in a Python shell (the module filename has a hyphen, so load it via importlib like the test suite does):

```python
import importlib.util, os

spec = importlib.util.spec_from_file_location(
    "mini_rag", os.path.join("code", "mini-rag.py"))
rag_mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rag_mod)

rag = rag_mod.MiniRAG(top_k=2)
rag.index(rag_mod.SAMPLE_DOCS)
print(rag.answer("What does a REST API use HTTP methods for?"))
```

---

## How to test

```bash
# From the project root
python -m unittest discover -s tests -v
```

The suite covers: chunking math (sizes and overlap boundaries), indexing correctness, retrieval relevance (top result is the right document), top-k score ordering, word-mode and character n-gram mode, and that the generated answer actually quotes the retrieved passage.

---

## Interview talking points

**Chunking strategies**
- Chunk size trades precision against context: small chunks (100-200 words) retrieve precisely, large chunks give the LLM more context per hit. 256-512 tokens is a common production range.
- Overlap prevents answers from being split across chunk boundaries ("gradient descent up" ends one chunk, "dates weights" starts the next).
- Structured chunking (by section/heading) beats fixed windows for long documents. Recursive splitting (characters -> words -> sentences -> paragraphs) is what LangChain uses.

**Embedding**
- Sparse TF-IDF (what you built) is exact, cheap, interpretable, and still used in hybrid search; dense embeddings capture semantics ("car" matches "vehicle").
- The hashing trick trades a tiny collision noise for fixed memory and vocabulary-free operation; signed hashing keeps the bias near zero.
- Embeddings are not "meaning", they are geometry: cosine similarity measures direction, not magnitude.

**Hybrid search and reranking**
- Hybrid search runs BM25/TF-IDF (lexical) and dense retrieval (semantic) in parallel and fuses the score lists (e.g. Reciprocal Rank Fusion). It fixes the classic failure: misspellings and exact IDs break dense-only, paraphrases break lexical-only.
- Reranking (a cross-encoder scoring query-document pairs jointly) is the last stage: retrieve 50 candidates cheaply, rerank to top 5 for the LLM.

**Evaluation**
- Retrieval quality: hit rate and MRR (mean reciprocal rank).
- Answer quality: groundedness (does the answer come from the passages?) and faithfulness. This project's mock LLM always quotes passages, which is the property you are testing.

**Why this matters in interviews**
System design rounds for AI engineer roles at OpenAI, Anthropic, and every AI startup use RAG as the canonical case study. If you can derive the pipeline, explain chunking trade-offs, describe hybrid search and reranking, and discuss evaluation, you have answered 80% of the "build a chatbot over your documents" prompt. Being able to say "I implemented TF-IDF with the hashing trick from scratch" is a differentiator.

---

## Extension ideas

- Add BM25-style scoring and compare with TF-IDF on the same queries
- Implement Reciprocal Rank Fusion for hybrid retrieval
- Add a reranker stage that scores query-chunk pairs
- Persist the index to disk as JSON (index versioning)
- Swap the mock LLM for a real API behind the same interface (see module 11 LLMs)
