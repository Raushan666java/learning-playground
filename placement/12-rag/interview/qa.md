# RAG & Vector DBs — Interview Q&A

## Q1: What is RAG and why use it?
**A**: Retrieval-Augmented Generation (RAG) combines a retriever that fetches relevant documents from a knowledge base with an LLM that generates answers grounded in those documents. It reduces hallucination by grounding responses in real data, enables access to private/proprietary knowledge without retraining, keeps responses up-to-date as the knowledge base is updated, and provides citations for verifiability. RAG is preferred over fine-tuning when knowledge changes frequently or you need traceable answers.

## Q2: How do you choose a chunking strategy?
**A**: Chunk size depends on content type and model context window — typically 256-1024 tokens. Overlap (10-20%) preserves context across boundaries. Strategies: fixed-size (simple, fast), sentence-based (natural units), semantic chunking (split on topic shifts using embeddings), document-structure-based (split on headings, paragraphs). For code: function/class-level. For legal/medical: paragraph/section-level. Larger chunks improve context but reduce retrieval precision; smaller chunks improve precision but may lose context. Evaluate with retrieval recall@k at different chunk sizes.

## Q3: What's the difference between dense and sparse embeddings?
**A**: Dense embeddings (from neural models like text-embedding-3, BGE, E5) produce fixed-size vectors (384-4096 dim) capturing semantic meaning through learned representations. Sparse embeddings (BM25, TF-IDF, SPLADE) use high-dimensional vectors where non-zero values correspond to specific terms, excelling at exact keyword matching. Dense excels at semantic similarity ("car" ~= "automobile"); sparse excels at lexical matching (exact product codes, proper nouns). Neither alone is optimal — hybrid search combines both.

## Q4: How does hybrid search work?
**A**: Hybrid search runs dense vector search (semantic) and sparse/lexical search (BM25) in parallel, then fuses results using Reciprocal Rank Fusion (RRF) or weighted combination. RRF scores: `score(d) = sum(1 / (k + rank_i(d)))` across all retrieval methods, where k is typically 60. This balances semantic understanding with exact-match precision. Example: searching "Python error handling" finds both semantically related docs about exception patterns and docs containing exact keywords like "try-except". Implementation: Vespa, Weaviate, Qdrant, or pgvector with custom fusion.

## Q5: What is an embedding model and how do you pick one?
**A**: An embedding model converts text into dense vectors for similarity search. Selection criteria: 1) Dimension — 384 (fast, cheap) vs 4096 (accurate, expensive storage). 2) Max tokens — 512 vs 8192 (affects max chunk size). 3) Benchmark performance — MTEB leaderboard scores for your task type. 4) Domain — BAAI/bge-large for general, E5-Mistral for retrieval, PubMedBERT for biomedical. 5) Latency and cost — API-based (OpenAI) vs self-hosted (BGE, GTE). Always benchmark on your specific data before choosing.

## Q6: How do you evaluate a RAG system?
**A**: Retrieval metrics: recall@k (did we find the relevant chunks?), precision@k (are the retrieved chunks relevant?), MRR (how high are relevant results ranked?), NDCG (rank quality). Generation metrics: faithfulness (is the answer grounded in retrieved context?), answer relevance (does it address the query?), context precision (is the retrieved context specific?). Frameworks: RAGAS (automated eval with synthetic test sets), TruLens, DeepEval. Build a golden test set of 50-100 query-answer-context triplets. Track metrics across prompt and retrieval changes.

## Q7: What is a vector database and how does it work?
**A**: A vector database (Pinecone, Qdrant, Weaviate, Milvus, Chroma, pgvector) stores embeddings and performs Approximate Nearest Neighbor (ANN) search. Indexing algorithms: HNSW (Hierarchical Navigable Small World) — graph-based, fast queries, good recall. IVF (Inverted File Index) — partitions space into clusters, searches nearest clusters. Product Quantization — compresses vectors for memory efficiency. Traditional DBs use exact matching on structured data; vector DBs find "most similar" using cosine similarity, dot product, or L2 distance. Choose based on scale, latency, and managed vs self-hosted needs.

## Q8: How does the retriever component work in a RAG pipeline?
**A**: 1) User query is embedded using the same model used for documents. 2) Vector DB performs ANN search to find top-k most similar chunks (typically k=10-50). 3) Optional: re-rank retrieved chunks with a cross-encoder for better relevance. 4) Top chunks (3-5) are inserted into the LLM prompt as context. 5) LLM generates an answer grounded in that context. The critical constraint: the retriever and documents must use the same embedding model — mixing models produces meaningless similarity scores.

## Q9: What are common failure modes in RAG?
**A**: 1) Low retrieval recall — relevant chunks not found (fix: hybrid search, query expansion). 2) LLM ignores retrieved context — over-relies on parametric knowledge (fix: stronger prompt instructions, "answer only from context"). 3) Irrelevant chunks in context — dilutes the answer (fix: reranking, stricter retrieval thresholds). 4) Chunks exceed context window — critical info lost (fix: better chunking, summarization). 5) Query-document mismatch — user asks differently than the docs are written (fix: query rewriting, HyDE). 6) Hallucination despite context — model fabricates information not in retrieved docs.

## Q10: How do you implement a re-ranking step in RAG?
**A**: After initial retrieval (top-30 to top-50 from ANN), pass each chunk through a cross-encoder re-ranker (e.g., Cohere Rerank, BGE-reranker, ColBERT) that jointly scores query-chunk relevance. Cross-encoders are more accurate than bi-encoders (used for initial retrieval) because they process query and chunk together rather than independently. Keep the top-3 to top-5 re-ranked chunks for the LLM prompt. Adds 50-200ms latency but significantly improves answer quality. Use reranking when retrieval precision is more important than speed.

## Q11: What is HyDE (Hypothetical Document Embeddings)?
**A**: HyDE first asks the LLM to generate a hypothetical answer to the query, then embeds that hypothetical answer to search for similar real documents. The intuition: a generated answer is semantically closer to relevant documents than the original query. Steps: 1) LLM generates hypothetical document. 2) Embed the hypothetical document. 3) Search vector DB with hypothetical embedding. 4) Return the real documents most similar to the hypothetical one. Useful when queries are short or vague but documents are long and detailed.

## Q12: What is metadata filtering and why does it matter?
**A**: Metadata filtering narrows vector search to a subset of documents based on structured attributes (date, category, source, access level) before or alongside semantic similarity search. Example: search for "quarterly revenue" but only in documents from the Finance department published in Q4 2024. Implemented as pre-filter (narrow by metadata first, then search vectors) or post-filter (search vectors, then filter results). Critical for: access control, recency bias, domain-specific search. Most vector DBs support metadata filtering natively (Pinecone namespaces, Qdrant payload filters).

## Q13: How do you handle incremental indexing in RAG?
**A**: When documents are added, updated, or deleted, the knowledge base must stay synchronized. Strategies: 1) Full re-embedding — simple but expensive for large corpora. 2) Delta indexing — embed only new/changed documents, track document IDs. 3) Change data capture — trigger re-embedding from database CDC events. 4) Versioned embeddings — store document version with each embedding. Handle deletions by removing vectors by document ID. Handle updates by deleting old chunks and inserting new ones. Monitor index freshness and implement a re-embedding schedule for critical data sources.

## Q14: When should you NOT use RAG?
**A**: RAG is not always the best approach. Skip RAG when: 1) The knowledge is already embedded in the model (common knowledge, general reasoning). 2) You need consistent behavioral changes (use fine-tuning for style/format). 3) Data is too structured — use SQL/API calls instead of vector search for precise lookups. 4) The domain is too small — fine-tune on the full dataset rather than building retrieval infrastructure. 5) Latency requirements are extreme — retrieval adds 100-500ms. 6) You need mathematical/logical reasoning — RAG provides facts but doesn't improve reasoning.

## Q15: How do agents and RAG work together?
**A**: An agent can dynamically decide when and what to retrieve rather than always retrieving. The agent: 1) Analyzes the query. 2) Decides which knowledge source to query (vector DB, API, SQL, web search). 3) Reformulates the query for optimal retrieval. 4) Evaluates retrieved information for relevance and completeness. 5) Decides if more retrieval is needed (multi-hop). 6) Synthesizes the final answer. This "agentic RAG" avoids wasting context on irrelevant retrievals and enables adaptive, multi-step research patterns.

---

## Q16: How do you handle multi-hop reasoning in RAG?
**A**: Multi-hop reasoning requires retrieving information from multiple documents to answer a single question. Example: "Who was the CEO of the company that acquired X?" requires finding what company acquired X, then finding its CEO. Strategies: 1) Iterative retrieval — the agent retrieves, reasons, then formulates a new query based on intermediate results. 2) Graph RAG — build a knowledge graph from documents and traverse relationships. 3) Query decomposition — break the question into sub-questions, retrieve for each, then synthesize. 4) Map-reduce — retrieve chunks for each entity, then combine.

## Q17: What is the difference between naive RAG, advanced RAG, and modular RAG?
**A**: Naive RAG: simple retrieve-then-generate pipeline — embed query, fetch top-k chunks, stuff into prompt, generate. Basic but often insufficient for production. Advanced RAG: adds preprocessing (query rewriting, expansion, HyDE) and postprocessing (reranking, compression, filtered generation). Modular RAG: decomposes the pipeline into interchangeable components (retriever, reranker, generator, router) that can be configured per use case. Production systems are typically advanced or modular, allowing independent optimization of each component.

## Q18: How do you design a production RAG pipeline end-to-end?
**A**: 1) Ingestion: parse documents (PDF, HTML, DOCX), chunk with overlap, generate embeddings, store in vector DB with metadata. 2) Retrieval: embed query, run hybrid search (dense + BM25), rerank, filter by metadata. 3) Generation: construct prompt with retrieved chunks and system instructions, call LLM, parse output. 4) Post-processing: validate output schema, check faithfulness, extract citations. 5) Monitoring: log queries, retrieved chunks, and responses; track latency, cost, and user feedback. 6) Iteration: use production logs to build eval sets, measure retrieval recall@k and faithfulness, improve chunking/prompts accordingly.

## Q19: What is query rewriting in RAG and why is it needed?
**A**: Raw user queries are often poorly formed for retrieval — too short, ambiguous, contain conversational references, or use different vocabulary than the documents. Query rewriting: 1) Expands short queries with context ("What are the benefits?" -> "What are the benefits of RAG over fine-tuning?") 2) Reformulates conversational queries into standalone questions. 3) Rewrites queries to match document language (domain-specific synonyms). 4) Decomposes complex multi-part queries. Implemented by prompting an LLM or using lightweight rewrite models like query2doc. Improves retrieval recall by aligning query representation with document representation.

## Q20: What are graph-based and memory-based RAG architectures?
**A**: Graph RAG (Microsoft, 2024) builds a knowledge graph from documents — entities and relationships — then performs community detection to summarize and answer queries that span multiple documents. Handles global questions ("summarize all findings about X across all docs") that flat vector search struggles with. Memory RAG stores past question-answer pairs for reuse — similar questions retrieve previous successful answers, improving consistency and reducing latency. Self-RAG (Asai 2023) teaches the model to self-reflect on whether retrieved content is needed and whether its answer is supported by the retrieved evidence.

## Q21: How do you handle the "query-document vocabulary mismatch" problem?
**A**: Users often ask questions using different vocabulary than the documents use. "How do I fix my car not starting?" may need to match docs titled "Battery troubleshooting." Solutions: 1) Query expansion — add synonyms, related terms via thesaurus or LLM. 2) HyDE — generate a hypothetical answer and embed it (semantic alignment). 3) Dense embeddings — capture semantic similarity beyond surface form, partially solving this. 4) Term-boosting — boost BM25 weights on critical terms from the query. 5) Index-time expansion — add aliases/synonyms to stored chunks. 6) Query rewriting — convert informal queries to formal document-style language.

## Q22: How do you measure and control RAG latency?
**A**: RAG pipeline latency is additive: embedding query (~10-50ms) + vector search (~5-50ms) + reranking (~50-200ms for 50 chunks) + LLM generation (dominant, 1-10s depending on output length). Strategies to reduce latency: 1) Cache embeddings of frequent queries. 2) Reduce retrieved chunk count (top-10 instead of top-50). 3) Use a faster reranker (ColBERT-notebook) or skip reranking. 4) Stream LLM output to mask generation latency. 5) Use a smaller/faster LLM for simple answers. Quantize retrieval indexes (PQ) for faster search. 6) Precompute document embeddings at index time — never embed documents at query time.

## Q23: What is a "chunking quality" problem and how do you diagnose it?
**A**: Poor chunking degrades both retrieval and generation. Symptoms: split entities across boundaries, inconsistent chunk lengths, loss of document context, and irrelevant chunks retrieved for queries. Diagnosis: 1) Examine chunk boundaries — do sentences get split mid-statement? 2) Test retrieval with known queries — check recall@k. 3) Inspect retrieved chunks — are they self-contained and meaningful? 4) Compare fixed-size chunking vs semantic vs hierarchical chunking on your data. Fixes: use sentence-aware boundaries, add 10-20% overlap, use structure-aware chunking (section headings), or use parent-child chunking (store small chunks for retrieval but retrieve their larger parent section for context).

## Common Mistakes

- **Using the wrong embedding model for documents vs queries**: The retriever and all documents must use the same embedding model. Using different models produces meaningless similarity scores.
- **Chunking too large or too small**: Chunks of 2000+ tokens dilute relevant information and exceed LLM context limits. Chunks of 50 tokens lose context and produce fragmented answers. Aim for 256-1024 tokens with 10-20% overlap.
- **Ignoring metadata filtering**: Without filtering, searches return irrelevant documents from unrelated sources, domains, or time periods, wasting context window space.
- **Not re-ranking after initial retrieval**: Bi-encoder embeddings are fast but less accurate than cross-encoder reranking. A reranker with top-5 from top-30 retrieval is the standard production pattern.
- **Assuming vector search alone is sufficient**: Keyword search handles exact matches (codes, names, IDs) that semantic search misses. Always consider hybrid search.
- **Building RAG when SQL would suffice**: If data is structured and queries are precise ("show orders > $500"), use SQL, not vector search. RAG is for unstructured knowledge.
- **Not evaluating retrieval quality separately from generation**: Bad answers can come from good retrieval (LLM problem) or bad retrieval (retriever problem). Measure recall@k independently from faithfulness.
- **Forgetting to update the knowledge base**: Stale documents produce outdated answers. Implement incremental indexing and monitor document freshness.

---

## Chapter Quiz (5 MCQ)

**Q1**: You have a RAG system where retrieved chunks are relevant but the LLM still produces incorrect answers. What is the most likely issue?

- A) Bad chunking strategy
- B) The LLM is not following the "answer from context" instruction properly
- C) The embedding model is wrong
- D) The vector database is too slow

**Answer: B**

**Q2**: What is the purpose of Reciprocal Rank Fusion (RRF) in hybrid search?

- A) To reduce the number of retrieved documents
- B) To combine rankings from multiple retrieval methods (dense + sparse) into a unified score
- C) To re-rank documents using a cross-encoder
- D) To compress embeddings for faster search

**Answer: B**

**Q3**: You need to search a knowledge base containing medical documents but only allow each user to access documents assigned to their department. What should you implement?

- A) Increase the chunk size
- B) Metadata filtering with department attributes
- C) Use a larger embedding model
- D) Remove the re-ranking step

**Answer: B**

**Q4**: What is the key difference between a bi-encoder and a cross-encoder for retrieval?

- A) Bi-encoder is faster but less accurate; cross-encoder processes query and document jointly for better accuracy
- B) Cross-encoder is faster but less accurate
- C) They produce the same quality of results
- D) Bi-encoder can only handle short texts

**Answer: A**

**Q5**: When should you prefer fine-tuning over RAG?

- A) When your knowledge base changes frequently
- B) When you need the model to consistently produce outputs in a specific style or format
- C) When you need citations for every answer
- D) When you have no labeled training data

**Answer: B**

---

## Next

- `11-llms/interview/qa.md` — LLM prompt engineering and application design
- `13-agents/interview/qa.md` — AI agent architecture and tool orchestration
- `10-nlp/interview/qa.md` — NLP and Transformer fundamentals
- `placement/12-rag/practice/` — Hands-on RAG pipeline practice files
