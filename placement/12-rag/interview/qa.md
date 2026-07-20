# RAG & Vector DBs — Interview Q&A

## Q1: What is RAG and why use it?
**A**: Retrieval-Augmented Generation (RAG) combines a retriever that fetches relevant documents from a knowledge base with an LLM that generates answers grounded in those documents. It reduces hallucination, enables access to private data, and keeps the model up-to-date without retraining.

## Q2: How do you choose a chunking strategy?
**A**: Optimal chunk size depends on your content and model context window—typically 256–1024 tokens. Overlap between chunks (10–20%) preserves context across boundaries. For structured docs, use semantic chunking (paragraphs or sections); for code, use function-level chunks.

## Q3: What's the difference between dense and sparse embeddings?
**A**: Dense embeddings (e.g., from text-embedding-ada-002) are fixed-size vectors capturing semantic similarity through neural networks. Sparse embeddings (e.g., BM25 or SPLADE) use term-frequency-based vectors that excel at exact keyword matching. Hybrid search combines both for best results.

## Q4: How does hybrid search work?
**A**: Hybrid search runs a dense vector search (semantic) and a sparse/keyword search (lexical) in parallel, then fuses results using reciprocal rank fusion (RRF). RRF scores each document as `1/(k + rank)`, ranked separately for each method, balancing semantic understanding with exact-match precision.

## Q5: What is an embedding model and how do you pick one?
**A**: An embedding model converts text into dense vectors. Key selection criteria: embedding dimension (trade-off between speed and accuracy), max input tokens, domain performance (e.g., BAAI/bge-large for general, e5-mistral for retrieval), and latency requirements.

## Q6: How do you evaluate a RAG system?
**A**: Evaluate retrieval with recall@k and mean reciprocal rank (MRR). Evaluate generation with faithfulness (is the answer grounded in retrieved docs?), answer relevance, and context precision. Use frameworks like RAGAS or TruLens for automated metrics.

## Q7: What is a vector database and how does it compare to a traditional DB?
**A**: A vector DB (e.g., Pinecone, Qdrant, Milvus) stores and indexes embeddings for efficient approximate nearest neighbor (ANN) search. Unlike traditional DBs that filter by exact values, vector DBs find "most similar" items using distance metrics like cosine similarity or L2 distance.

## Q8: How does the retriever component work in a RAG pipeline?
**A**: User queries are embedded using the same model as the documents. The vector DB performs ANN search to find the top-k most similar document chunks. These chunks are inserted into the LLM prompt as context, and the LLM generates an answer grounded in that context.

## Q9: What are common failure modes in RAG?
**A**: The retriever may miss relevant chunks (low recall), the LLM may ignore retrieved context (over-relying on parametric knowledge), or chunks may exceed the context window. Mitigations include hybrid search, prompt engineering ("answer from context only"), and re-ranking.

## Q10: How do you implement a re-ranking step in RAG?
**A**: After initial retrieval (top-50), a cross-encoder re-ranker scores each chunk against the query jointly, producing more accurate relevance scores than bi-encoder embeddings. Keep the top-3 to top-5 re-ranked chunks for the LLM prompt, improving accuracy with minimal latency cost.
