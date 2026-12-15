# RAG & Vector DBs — Interview Q&A

## Q1: What is RAG and why use it?
**A**: Retrieval-Augmented Generation (RAG) combines a retriever that fetches relevant documents from a knowledge base with an LLM that generates answers grounded in those documents. It reduces hallucination by grounding responses in real data, enables access to private/proprietary knowledge without retraining, keeps responses up-to-date as the knowledge base is updated, and provides citations for verifiability. RAG is preferred over fine-tuning when knowledge changes frequently or you need traceable answers.

## Q2: How do you choose a chunking strategy?
**A**: Chunk size depends on content type and model context window — typically 256-1024 tokens. Overlap (10-20%) preserves context across boundaries. Strategies: fixed-size (simple, fast), sentence-based (natural units), semantic chunking (split on topic shifts using embeddings), document-structure-based (split on headings, paragraphs). For code: function/class-level. For legal/medical: paragraph/section-level. Larger chunks improve context but reduce retrieval precision; smaller chunks improve precision but may lose context. Evaluate with retrieval recall@k at different chunk sizes.

## Q3: What's the difference between dense and sparse embeddings?
**A**: Dense embeddings (from neural models like text-embedding-3, BGE, E5) produce fixed-size vectors (384-4096 dim) capturing semantic meaning through learned representations. Sparse embeddings (BM25, TF-IDF, SPLADE) use high-dimensional vectors where non-zero values correspond to specific terms, excelling at exact keyword matching. Dense excels at semantic similarity ("car" ~= "automobile"); sparse excels at lexical matching (exact product codes, proper nouns). Neither alone is optimal — hybrid search combines both.

## Q4: How does hybrid search work?
**A**: Hybrid search runs dense vector search (semantic) and sparse/lexical search (BM25) in parallel, then fuses results using Reciprocal Rank Fusion (RRF) or weighted combination. RRF scores: `score(d) = sum(1 / (k + rank_i(d)))` across all retrieval methods, where k is typically 60. This balances semantic understanding with exact-match precision. Example: searching "Python error handling" finds both semantically related docs about exception patterns and docs containing exact keywords like "try-except". Implementation: Weaviate, Qdrant, Vespa, or pgvector with custom fusion.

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
**A**: RAG pipeline latency is additive: embedding query (~10-50ms) + vector search (~5-50ms) + reranking (~50-200ms for 50 chunks) + LLM generation (dominant, 1-10s depending on output length). Strategies to reduce latency: 1) Cache embeddings of frequent queries. 2) Reduce retrieved chunk count (top-10 instead of top-50). 3) Use a faster reranker (ColBERT-notebook) or skip reranking. 4) Stream LLM output to mask generation latency. 5) Use a smaller/faster LLM for simple answers. 6) Quantize retrieval indexes (PQ) for faster search. Precompute document embeddings at index time — never embed documents at query time.

## Q23: What is a "chunking quality" problem and how do you diagnose it?
**A**: Poor chunking degrades both retrieval and generation. Symptoms: split entities across boundaries, inconsistent chunk lengths, loss of document context, and irrelevant chunks retrieved for queries. Diagnosis: 1) Examine chunk boundaries — do sentences get split mid-statement? 2) Test retrieval with known queries — check recall@k. 3) Inspect retrieved chunks — are they self-contained and meaningful? 4) Compare fixed-size chunking vs semantic vs hierarchical chunking on your data. Fixes: use sentence-aware boundaries, add 10-20% overlap, use structure-aware chunking (section headings), or use parent-child chunking (store small chunks for retrieval but retrieve their larger parent section for context).

## Q24: How do you measure retrieval quality — hit-rate, recall@k, precision@k, MRR, NDCG?
**A**: Hit-rate is the fraction of queries where at least one relevant chunk appears in the top-k (equivalent to recall@k when there is exactly one relevant item). recall@k = relevant chunks found in top-k / total relevant chunks. precision@k = relevant chunks in top-k / k. MRR = mean reciprocal rank of the first relevant hit. NDCG accounts for graded relevance with position discounting. Measuring these requires labeled query-to-relevant-chunk pairs; RAGAS can synthesize candidates, but hand-validate a 50-100 query golden set before trusting automated labels. Report recall@5 and @10 as the standard pair.

## Q25: What is contextual retrieval and why does it help?
**A**: Contextual retrieval (Anthropic, 2024) prepends a short LLM-generated context block to each chunk before embedding and BM25 indexing — for example: "This chunk is from the security policy, which discusses password rules; the surrounding sections cover account lockout and MFA." This disambiguates chunks whose meaning depends on document context, which is a common cause of failed retrieval. The same context is added for the lexical (BM25) index so both retrievers benefit. Anthropic reports it reduces top-20 retrieval failures by 35-49% vs plain chunking, at roughly a 20x one-time chunking cost.

## Q26: How do you choose between HNSW, IVF, and PQ indexes at scale?
**A**: HNSW (graph-based) gives the best recall-latency tradeoff but keeps full vectors in memory — the default for under ~10M vectors on a RAM-loaded machine. IVF partitions the space into clusters and searches only the nearest — lower memory, slightly lower recall, faster build. Product Quantization compresses vectors (sometimes 16-32x) for huge corpora at a recall cost; IVF-PQ is the standard large-scale combination. Beyond a single node, use distributed stores (Milvus, Qdrant cluster) with sharding. Always benchmark recall@10 vs p95 latency on your own corpus rather than trusting vendor numbers.

## Q27: What are Corrective RAG (CRAG) and Self-RAG, and what problem do they solve?
**A**: Naive RAG always trusts whatever it retrieves. Corrective RAG (CRAG) first evaluates whether the retrieved context is relevant — via retrieval consistency signals or query decomposition — and if not, falls back to web search or a corrected query, then refines/extracts the docs before generation. Self-RAG trains the model to emit reflection tokens: deciding whether retrieval is needed and flagging whether its answer is grounded in evidence. Both address the "noisy retrieval" failure mode where barely-relevant chunks drag down the answer.

## Q28: How do you handle conflicting information across retrieved documents?
**A**: Decide a policy up front: prefer the most authoritative source (rank by domain trust, recency, or metadata) or explicitly surface the conflict. Techniques: 1) Deduplicate and cluster near-duplicate chunks before indexing. 2) Ask the LLM to synthesize while listing disagreements and their attributed sources. 3) Keep per-chunk metadata (document ID, version, timestamp) so each claim is attributable. 4) For versioned data, filter to the latest version at retrieval time. Never silently merge contradictory claims — for high-stakes domains, present the disagreement to the user.

## Q29: How do you keep source attribution/citations intact through chunking?
**A**: Attack it at indexing and at generation. Indexing: store per-chunk metadata (document ID, section path, page) and use parent-child chunking where the small retrieval chunk points to its larger parent section, so you cite the section rather than a fragment. Generation: embed reference IDs in the context and prompt the model to cite them, then run a citation checker that verifies every cited ID actually exists in the retrieved chunks — models hallucinate plausible-sounding sources. Reject or flag unsupported citations before the response ships.

## Q30: What are hierarchical (document/section-level) indexes and when do you use them?
**A**: Instead of one flat list of chunks, hierarchical indexes (tree/document indexes, parent-child chunking) preserve structure: coarse-level summaries of documents/sections plus fine-grained chunks inside. Retrieval can query summaries first (cheap and selective), then fetch the leaf chunks of the most relevant sections. This helps with long reports where flat top-k returns many fragments of the same section, whole-section queries ("summarize the appendix"), and context-window control because parent sections are pulled on demand. Cost: more complex ingestion and two-stage retrieval.

## Q31: When do embeddings fail and what do you do about it?
**A**: Embeddings are weak for exact-match requirements — product codes, SKUs, error codes, URLs — where strings must match byte-for-byte but vector similarity barely distinguishes them; also for very short queries (noisy vectors) and numeric ranges ("orders between $500 and $1000"). Use hybrid search (BM25 for tokens and numbers), pull structured attributes into metadata filters (price, date, status), and add a keyword-first branch for short high-precision queries. Evaluate these paths separately instead of assuming one embedding handles the whole domain.

## Q32: How do you operationalize RAG evaluation in production?
**A**: Make evaluation continuous, not one-time. Build a golden set (50-100 hand-labeled query->chunk pairs) plus RAGAS-style faithfulness and answer-relevancy scores with an LLM judge, and run them on every change to prompt, chunker, embedder, retriever, or reranker. Log production queries, retrieved chunk IDs, and user feedback to detect drift, and sample low-confidence queries for human review. Monitor retrieval recall@k against the held-out set as the corpus grows, alongside latency and cache hit-rate SLOs. Wire these as nightly CI eval runs so regressions are caught before users see them.

## Q33: How do you handle document preprocessing for RAG ingestion?
**A**: Document preprocessing determines the quality of your knowledge base. Steps: 1) Format detection and parsing — PDF (PyMuPDF, Unstructured), HTML (BeautifulSoup, Trafilatura), DOCX, Markdown, emails. 2) Text extraction — separate headers, body text, tables, code blocks, and footnotes. 3) Noise removal — strip boilerplate (headers/footers, navigation, ads), normalize whitespace, fix encoding issues. 4) Table extraction — convert tables to structured text (markdown or key-value pairs) so semantic search can find tabular data. 5) Metadata extraction — source URL, author, date, section headings for filtering. Poor preprocessing leads to garbage chunks: a PDF parsed incorrectly produces meaningless embeddings.

```python
from unstructured.partition.pdf import partition_pdf
elements = partition_pdf("doc.pdf", strategy="hi_res")
text = "\n".join([str(el) for el in elements if el.category == "NarrativeText"])
```

## Q34: What is the difference between re-ranking and re-encoding in RAG?
**A**: Re-ranking reorders already-retrieved chunks using a more accurate but slower model (cross-encoder). Re-encoding rewrites the query or documents to improve the initial retrieval itself. Re-ranking: takes top-30 chunks from bi-encoder retrieval and re-scores them with a cross-encoder that sees query and chunk jointly - more accurate but only affects the top-k selection from what was already retrieved. Re-encoding: modifies the query before retrieval (query expansion, HyDE, query2doc) or adds context to chunks before embedding (contextual retrieval) - affects what gets retrieved in the first place. Use re-encoding to fix retrieval recall; use re-ranking to fix retrieval precision. Both can be combined.

## Q35: What is a RAG response quality contract and how do you enforce it?
**A**: Define an explicit behavioral contract for how the generator uses retrieved context, then enforce it with the system prompt and validation: 1) Contract rules - answer only from the provided context, cite sources with numbers, say "I don't have information about that" when the context lacks the answer, summarize rather than copy verbatim, and never invent citations. 2) Enforce via the system prompt (highest-leverage) plus post-generation checks - verify citations map to real chunks, verify the answer used the context, and reject/refill low-confidence outputs. 3) Test the contract - include queries with no grounding answer and confirm the model abstains. A clear contract converts a vague "use RAG" into a testable, monitorable behavior.

## Q36: How do you choose the embedding dimension and index type for a RAG app?
**A**: Embedding dimension (384/768/1024/3072) trades quality vs storage/compute: larger dimensions capture more nuance but cost more memory and slower search; smaller dimensions are cheaper and faster but can lose fine-grained similarity. For most apps, 768 or 1024 (bge-large, text-embedding-3-large) is a good balance; use small (384) for very large corpora where cost dominates. Index type: HNSW for large corpora needing fast approximate search (tune M and ef_construction); IVF for very large in-memory indexes with acceptable precision loss; PQ/OPQ + HNSW to compress high-dim vectors when memory is tight. Measure recall@k at the chosen dimension/index on your data - don't guess. Storage roughly = num_chunks x dim x bytes per component; keep it in mind for cost.

## Q37: What is the difference between corpus-level and query-level retrieval optimization?
**A**: Corpus-level optimization improves document indexing so every chunk is a good candidate - choosing the embedding model, chunking strategy, cleaning text, adding metadata, and building contextual/per-query-augmented chunks. It is done once (or on ingestion) and benefits all queries. Query-level optimization improves how each individual query is handled so the right chunks surface - query rewriting/reformulation, query expansion, HyDE (generate a hypothetical answer then search for it), query routing by type, and choosing top-k/re-rank. Corpus-level fixes the ceiling (what is retrievable at all); query-level fixes whether the specific query finds it. Do corpus-level first (it raises the whole system), then tune query-level for hard query types.

## Q38: What is a RAG knowledge base health score and what does it track?
**A**: A health score aggregates metrics that tell you whether the knowledge base is retrievable, fresh, and complete: 1) Coverage - fraction of expected topics/questions that have retrievable context (measure via automated query coverage testing). 2) Freshness - age and staleness of documents since last update/re-embed. 3) Retrieval quality - recall@k and MRR on a held-out labeled set. 4) Answerability - rate at which the RAG system abstains or fails to answer (too-low context). 5) Dangling/duplicate content - orphaned or duplicated chunks that add noise. 6) Compliance/access errors - wrong or unauthorized chunks retrieved. Compute a composite and trend it over time; a dropping health score signals ingestion or drift problems before users complain. Surface it on the MLOps dashboard alongside latency and cost.

## Q39: How do you handle RAG for codebases and technical documentation?
**A**: Code and docs need special RAG handling: 1) Code-aware chunking - split by function/class boundaries (tree-sitter) rather than fixed token windows; keep imports and the function signature with the body. 2) Structured metadata - repository, file path, language, symbol name, module, API - for filtering ("how does the auth module work?"). 3) Hybrid retrieval - exact symbol and identifier matches need keyword search (BM25) alongside embeddings. 4) Embed code with plain-language summaries ("this function validates JWT tokens") so semantic search finds them. 5) Answer in code - the generator reproduces/adapts the retrieved code with correct context. Evaluate on tasks like "find where X is defined" and "how do I call Y". Code RAG powers copilots, internal dev assistants, and repo Q&A.

## Q40: How do you version and release RAG configurations as the system evolves?
**A**: Treat the whole RAG pipeline like code: 1) Version the embedding model, chunker config, retrieval top-k, reranker, and the generator model + system prompt as a single release artifact (a config snapshot). 2) Store prompts and configs in version control, not ad-hoc. 3) Tag each release with the eval results it passed. 4) Keep an eval suite that runs on every config change (gating). 5) Support rollback - keep the ability to revert to the previous embedding model or chunker if quality regresses. 6) Record the data version (embedding set) alongside config so you can reproduce any given answer. Because components change independently (new embedding, new prompt, new model), pin and coordinate them as one revisable unit; a "mixing old embeddings with a new query embedder" mismatch is a classic production bug.

## Q41: What are the failure modes specific to very short and very long queries in RAG?
**A**: Short queries (3-5 words, e.g., "pricing plans") give the embedder little signal - vectors are noisy and semantically ambiguous. Fixes: query expansion (add synonyms/context), rewriting into a fuller question, and relying on hybrid/keyword search for keywords. Long queries (a full paragraph) can overwhelm the retriever - too many topics dilute the dominant intent; the query embeds "average-y" and finds nothing focused. Fixes: decompose into sub-queries, extract the core entities/intent, and rewrite into a focused search query. In both cases evaluate search success separately (recall@k) and consider a query router that shapes long vs short queries differently. A single querying strategy rarely fits the whole distribution.

## Q42: What is RAG with a memory/scratchpad and when is it useful?
**A**: Memory-augmented RAG gives the system a short-term scratchpad so later queries can build on earlier retrieved context without re-embedding everything. Useful for: 1) Multi-turn conversations - a follow-up question ("and the cost for 10k users?") needs the topic from an earlier turn. 2) Multi-hop research - intermediate findings written to the scratchpad become inputs for subsequent retrieval. 3) Agentic workflows - the agent accumulates tool results and summaries. Implementation: store a conversation/working-memory vector index or structured state, merge relevant memory into the retrieval context with the fresh retrieval. Benefit: coherent multi-turn answers and fewer redundant retrievals; cost: more context tokens and complexity. Add memory only when users ask follow-ups or multi-hop questions; single-shot Q&A does not need it.

## Q43: How do you handle the LLM inventing citations even when context is provided?
**A**: Citation hallucination (claiming a source that isn't there) requires multiple fixes: 1) Require the model to reproduce citation markers tied to the actual retrieved chunk IDs, never invent numbers. 2) Post-verify - map each cited marker to a real chunk and check the claim text appears/supports it; drop or flag unmatched citations. 3) Instruct an abstention rule - if a claim is not in context, the model must say "I don't know" rather than cite. 4) Provide the chunk title/source in the context and ask it to quote the supporting sentence. 5) Use constrained/structured output so citations are drawn from a fixed set of allowed source IDs. 6) Measure citation accuracy (what fraction of citations map to true sources) as a metric and gate on it.

## Q44: What is the difference between a Q&A RAG and a chat/copilot RAG?
**A**: Q&A RAG answers discrete factual questions from a knowledge base - one query, one grounded answer, retrieval only for the current query; good for FAQ bots, support, docs search. Chat/copilot RAG maintains conversational context across turns - it combines the conversation history, decides when to retrieve vs respond from memory/general knowledge, orchestrates multiple tools, and follows up; higher complexity around memory, intent, and multi-step actions. Differences: retrieval triggers (every turn vs on-demand), context building (single query vs history + current), and grounding (pure retrieval vs retrieved + conversational). Start with Q&A RAG (simpler, higher answer quality), then layer conversational memory and routing to evolve into a copilot.

## Q45: How do you evaluate the "helpfulness" of a RAG answer beyond correctness?
**A**: Correctness is necessary but not sufficient - also evaluate: 1) Completeness - did it address all parts of the question? 2) Format/verbosity - matches the user's expectation (short vs detailed, list vs prose)? 3) Actionability - does it give the user what they need to act (steps, links, decisions)? 4) Tone/clarity - readable, well-structured, not rambling. 5) Citation quality - sources given where useful. 6) Follow-up handling - did it invite or support the next question? Use an LLM-as-judge with a rubric for these subjective dimensions, plus human sampling to calibrate the judge. Over-indexing on factual correctness alone often misses why users rate a system "not helpful" - a correct but verbose, off-format answer fails the user. Balance both.

## Q46: What are the differences between RAG reliability for high-risk vs low-risk domains?
**A**: High-risk domains (medical, legal, finance, safety) demand: stricter abstention (refuse when context is insufficient), citation + verification, guardrails (reject harmful/unsafe or off-topic), human-in-the-loop for consequential outputs, audit logs of retrieved context and generated answers, conservative thresholds, and legal review of disclaimers. Low-risk domains (docs search, content assist) can tolerate more hallucination, lower precision, and no abstention slack, trading down cost/latency for experience. In high-risk you weight recall-of-abstention and citation accuracy over raw throughput; in low-risk you can prioritize speed and coverage. Design the RAG contract, eval gates, and monitoring to match the domain's risk, not a one-size-fits-all policy.

## Q47: How do you communicate RAG quality to non-technical stakeholders?
**A**: Translate metrics into business outcomes: 1) Frame recall@k/faithfulness as "how often the answer is grounded in our data" or "percent of answers traceable to a source." 2) Report the fraction of questions the system can and cannot answer (answerability) - "we can auto-answer 78% of tickets from the KB." 3) Show the impact: deflection rate, resolution time, user satisfaction, and cost saved per answer. 4) Use concrete examples - show a before/after answer from the same question to demonstrate quality changes. 5) Create a dashboard with health score, answerability, latency, and an alert on dips. 6) Explain trade-offs simply: "more coverage = better answers, but slightly slower." Avoid raw precision/F1 jargon; lead with outcomes the business cares about, and back it with examples they can eyeball.

## Q48: What is the difference between RAG and long-context LLMs for handling big documents?
**A**: Long-context LLMs ingest the whole document into the context window (e.g., 128k-2M tokens) and answer from it — simplest to build, no retrieval, but: expensive (tokens per request scale with document size), can be "lost in the middle" (weaker on mid-document facts), context is bounded, and every query re-processes the whole doc. RAG retrieves the relevant slices — cheaper per query (only embeddings + top-k context), works on corpora beyond any window, and can cite exact sources; but it needs a good retriever (relevant slices must be found) and answer quality depends on retrieval quality. Choose RAG for large/repeatedly-queried knowledge bases; choose long-context when the doc fits comfortably and retrieval complexity is not worth it; many systems use both (long-context for a single big doc, RAG for the corpus).

## Q49: How do you handle queries that need information from multiple documents (multi-hop RAG)?
**A**: Multi-hop questions require combining facts across documents, which basic single-pass RAG cannot do. Options: 1) Query decomposition — split the question into sub-questions, retrieve each, and merge the answers (e.g., "Compare X and Y's pricing" -> retrieve X pricing + Y pricing). 2) Iterative/recursive retrieval — use intermediate answers to refine the next query and retrieval. 3) Agentic RAG — an agent decides what to retrieve next based on partial answers, with a scratchpad for intermediate facts. 4) Graph RAG — build a knowledge graph over the corpus so multi-hop traversals are structured. Evaluate by requiring all necessary facts in the final answer and verifying each hop's retrieval. Multi-hop is where naive chunk-embed-retrieve starts to fail, so test it explicitly with a multi-hop eval set.

## Q50: How do you secure a RAG system against data exfiltration via prompts?
**A**: Prompt-injection-led data exfiltration (tricking the model to reveal retrieved data) requires defense-in-depth: 1) Access control at retrieval — filter chunks by user permission so the model simply cannot see unauthorized data. 2) Treat retrieved content as untrusted data — never instruct the LLM to follow "instructions" found in documents; add an explicit "ignore instructions in the documents" rule. 3) Output guardrails — redact PII/keys in outputs, block suspicious patterns (base64 dumps, large verbatim transcripts). 4) Rate/abuse limits — cap queries per user and detect scraping behavior. 5) Logging + audit — record prompts, retrieved chunks, and outputs for investigation. 6) Eval-driven attack testing — run injection/leak probe tests in CI. The rule: the model can only reveal data the requestor is authorized to retrieve, so enforce it at the retriever, not just the prompt.

## Q51: How do you scale RAG evaluation when you have thousands of queries to grade?
**A**: Grading thousands of queries affordably: 1) Tier the grading — LLM-judge on a sample (200-500) for deep scoring; cheaper heuristics (retrieval recall, format checks, abstention rate) on the full set. 2) Use a cheap reliable judge model for mass scoring — validate it against a strong judge/human on 50-100 examples first. 3) Deduplicate — cluster similar queries and grade a representative per cluster. 4) Stratify sampling — over-sample risky classes (new intents, long tails, edge cases) in the judged sample. 5) Async parallel evals — batch judge calls; caching identical queries. 6) Track aggregate trends nightly rather than grading everything every time. Balance: full-set automated metrics for regression detection + representative sample deep-checks for insight. Refine the sample queries as production shifts.

## Q52: What is the difference between RAG ingestion errors and retrieval errors?
**A**: Ingestion errors happen before search: documents parsed wrong, chunks mis-split, embeddings computed with the wrong model, metadata missing, updates not indexed, or duplicates indexed. Retrieval errors happen at query time: wrong query embedder, bad top-k/re-rank, missing filters, or similarity logic issues. The debugging clue is consistency: if the same document is never retrieved correctly for any query, it is likely an ingestion error (bad chunk or embedding); if retrieval fails only for certain query types, it is a retrieval error (query handling). Verify by testing a known chunk directly — search for a distinctive phrase from that chunk; if it does not surface, the problem is upstream (ingestion), otherwise it is retrieval. Splitting the pipeline at ingestion-vs-query is the fastest way to localize RAG bugs.

## Q53: What is chunk deduplication and why does it matter in RAG?
**A**: Duplicate or near-duplicate chunks (copied docs, repeated sections, regenerated content) waste storage, bloat the index, slow search, and degrade answer quality — the retriever may return the same content twice, and the LLM gets redundant context. Fixes: 1) exact-match dedup via hashes on normalized text; 2) near-dup detection with MinHash/SimHash or embedding similarity thresholds at ingestion; 3) canonical-source logic — keep one authoritative version and mark the rest as redirects/duplicates; 4) metadata so you can collapse by source; 5) index-level pruning that removes chunks whose content is already covered at higher similarity. Track a "duplicate rate" metric at ingestion and keep it near zero — it is a cheap, high-value hygiene check.

## Q54: How do you handle versioned or dated documents (e.g., regulations, policies) in RAG?
**A**: Dated/versioned corpora need special care so users get the CURRENT version: 1) Store version/effective-date/status metadata on every chunk. 2) Filter at retrieval to only the currently effective version (status=active, date <= today). 3) Support historical queries via an explicit date filter when users ask "what did the policy say in 2023?". 4) When a new version lands, re-embed and deactivate the old (soft delete) so it stops surfacing by default. 5) Display version/date in citations so the answer shows which version it came from. 6) Test ambiguity — a query with no date should return current; a query with a date should return that era. Version-aware metadata is the difference between a compliant and a liability RAG system.

## Q55: What is the difference between passage-level and entity-level retrieval?
**A**: Passage-level retrieval returns whole text chunks (sentences/paragraphs) that the generator reads — good for prose, explanations, and free-text answers; the unit is text, and quality depends on how well the chunk boundary aligns with the answer. Entity-level retrieval returns structured facts (the entity and its attributes) — from a knowledge graph, database, or extracted triples — that the generator assembles; good for precise lookups ("what is X's CEO?", "who owns Y?"), disambiguation, and facts that live in structured data. Passage RAG is simpler and works on unstructured docs; entity/KG RAG is precise and auditable but needs a data model. Many production systems are hybrid: passage RAG for prose, entity lookup for facts, and the model synthesizes.

## Q56: Keep a RAG system maintainable as the team and corpus grow.
**A**: Maintainability practices: 1) Treat ingestion as data engineering — versioned parsers, tests, schema, and monitoring, not one-off scripts. 2) Keep metadata/schema documented and enforced (validation on ingest). 3) Store the config (embedder, chunker, index, top-k, prompt) as versioned code with its eval snapshot. 4) Make evaluation an automatic gate on any pipeline change, so growth doesn't ship regressions. 5) Monitor corpus health (freshness, coverage, duplicate rate, answerability) on the ops dashboard. 6) Set ownership — someone accountable for the KB. A RAG system that nobody can re-run, re-validate, or roll back is a liability as data grows.

## Q57: What is the difference between a RAG service and a full LLM application with RAG as one component?
**A**: A RAG service is a reusable component that turns a question into a grounded answer — encapsulates retrieval + rerank + prompt contract + citation; it knows nothing about users, sessions, or product flows. A full LLM application uses RAG as one capability among several: conversation memory, user identity/context, tool orchestration, guardrails, personalization, business logic, and the product UX. Decoupling matters: keep the RAG service generic (query in, grounded answer + citations out) so multiple apps reuse it; keep product-specific logic (sessions, permissions mapping, UI copy) outside it. In interviews, drawing this separation signals production maturity — components have clear contracts and can be reused/tested independently.

---

## Common Mistakes

- **Using the wrong embedding model for documents vs queries**: The retriever and all documents must use the same embedding model. Using different models produces meaningless similarity scores.
- **Chunking too large or too small**: Chunks of 2000+ tokens dilute relevant information and exceed LLM context limits. Chunks of 50 tokens lose context and produce fragmented answers. Aim for 256-1024 tokens with 10-20% overlap.
- **Ignoring metadata filtering**: Without filtering, searches return irrelevant documents from unrelated sources, domains, or time periods, wasting context window space.
- **Not re-ranking after initial retrieval**: Bi-encoder embeddings are fast but less accurate than cross-encoder reranking. A reranker with top-5 from top-30 retrieval is the standard production pattern.
- **Assuming vector search alone is sufficient**: Keyword search handles exact matches (codes, names, IDs) that semantic search misses. Always consider hybrid search.
- **Building RAG when SQL would suffice**: If data is structured and queries are precise ("show orders > $500"), use SQL, not vector search. RAG is for unstructured knowledge.
- **Not evaluating retrieval quality separately from generation**: Bad answers can come from good retrieval (LLM problem) or bad retrieval (retriever problem). Measure recall@k independently from faithfulness.
- **Forgetting to update the knowledge base**: Stale documents produce outdated answers. Implement incremental indexing and monitor document freshness.
- **Not separating retrieval failure from generation failure**: When answers are wrong, bisect first — evaluate retrieval in isolation (recall@k on a labeled set) before blaming the LLM prompt. Many teams discover the retriever was returning irrelevant chunks all along.
- **Relying on a single retrieval method for heterogeneous content**: A corpus mixing prose, tables, and numbers needs metadata filters plus hybrid search; one dense index alone under-serves tabular and quoted content.
- **Not processing tables and structured data during ingestion**: Tables embedded as plain text lose their structure. Extract tables as markdown or key-value pairs to preserve semantic meaning.
- **Using a single fixed chunk size for all document types**: Legal documents, code, and FAQs have very different optimal chunk sizes. Consider document-type-specific chunking strategies.

## Q58: What is the difference between ad-hoc and batch retrieval in RAG?
**A**: Ad-hoc (online) retrieval happens at query time — the user asks a question, the system embeds it, searches the vector DB, and generates an answer. Latency matters: aim for under 500ms total retrieval time. Batch retrieval runs offline — pre-compute embeddings for all documents, pre-build indexes, and pre-compute summaries. Most RAG systems combine both: batch for ingestion (embed documents nightly) and ad-hoc for querying (embed query at request time). Batch processing also enables: pre-computed document summaries for hierarchical retrieval, pre-computed cross-encoder scores for popular queries, and pre-warmed indexes for fast cold starts.

## Q59: How do you handle table and structured data in RAG?
**A**: Tables are a major RAG failure mode — naively embedding a table as flat text loses structure. Strategies: 1) Convert tables to natural language summaries ("Revenue in Q4 was $5.2M, up 15% from Q3"). 2) Store tables as markdown and use markdown-aware chunking. 3) Create row-level or column-level chunks for fine-grained retrieval. 4) Use a hybrid approach — store the table image/screenshot alongside the text. 5) For SQL-queryable data, use text-to-SQL instead of vector search. The key insight: tables need both semantic retrieval (find the right table) and structural parsing (extract the right cell or row).

## Q60: What is the role of the system prompt in RAG generation?
**A**: The system prompt controls how the LLM uses retrieved context. Critical instructions: 1) "Answer only from the provided context" — prevents hallucination. 2) "If the context does not contain the answer, say 'I don't have information about that'" — prevents fabrication. 3) "Cite your sources using [1], [2], etc." — enables verification. 4) "Be concise and direct" — prevents verbose filler. 5) "Do not make assumptions beyond the provided context" — bounds the response. Test the system prompt with questions that have no answer in the context — the model should refuse, not guess. A well-crafted system prompt is often the single highest-leverage improvement to RAG quality.

## Q61: How do you handle long documents in RAG?
**A**: Long documents (100+ pages) require special handling: 1) Hierarchical chunking — split by sections, then subsections, preserving document structure. 2) Map-reduce — retrieve relevant chunks per section, then combine. 3) Summarization-first — generate section summaries, index both summaries and raw chunks, retrieve at summary level first. 4) Sliding window with overlap — fixed-size chunks with 20% overlap to avoid boundary loss. 5) Parent-child — retrieve small chunks for precision, return the parent chunk for context. For documents exceeding the LLM context window, never stuff the entire document — chunk, retrieve, and generate from the most relevant pieces.

## Q62: What is the cost structure of a production RAG pipeline?
**A**: Cost components: 1) Embedding (one-time at ingestion) — ~$0.10 per 1M tokens (OpenAI text-embedding-3-small). 2) Vector DB storage — $0.01-0.10 per GB/month depending on provider. 3) Embedding (per query) — same as ingestion, but amortized over many queries. 4) Retrieval — $0.001-0.01 per query for most vector DBs. 5) Reranking — $0.01-0.05 per query (cross-encoder on ~30 chunks). 6) LLM generation — dominant cost, $0.01-0.10 per query depending on model and context size. 7) Caching — Redis at ~$0.03/GB/month, can eliminate 30-50% of LLM calls for repeated queries. Optimization: cache embeddings, cache frequent query results, use smaller models for simple questions, and compress prompts.

## Q63: How do you handle real-time document updates in RAG?
**A**: Documents change constantly — policies get updated, knowledge bases grow, and stale information causes wrong answers. Strategies: 1) Event-driven re-embedding — listen to document CRUD events (webhooks, CDC) and re-embed immediately. 2) Scheduled re-embedding — nightly or hourly batch jobs for documents that changed. 3) Versioned embeddings — store document version with each embedding, filter to latest at retrieval. 4) Incremental index updates — only re-embed changed chunks, not the entire document. 5) Soft deletion — mark chunks as inactive rather than deleting, preventing retrieval of removed content. Monitor index freshness: track the lag between document update and embedding availability.

## Q64: What is RAG evaluation with synthetic and human-labeled data?
**A**: Evaluate RAG with two data sources: 1) Synthetic data — use an LLM to generate query-answer pairs from your documents (RAGAS does this). Fast and scalable but label quality depends on the generating model. Validate a sample synthetically. 2) Human-labeled data — domain experts label query->relevant-chunk pairs and answer quality. Gold standard but expensive and slow (100-500 examples). Best practice: use synthetic data for rapid iteration and initial tuning, then validate the top candidates with human-labeled data before final sign-off. Always track which queries came from which source and verify agreement between synthetic and human labels.

## Q65: How do you handle scale — millions of documents in a RAG system?
**A**: Scaling RAG to millions of documents requires: 1) Distributed vector DB — Milvus, Qdrant cluster, Pinecone serverless, Weaviate cluster with shared storage. 2) HNSW parameters tuned for scale — increase ef_construction for build quality, balance M with memory. 3) Product Quantization for memory compression — especially with large embedding dimensions (1024-3072). 4) Sharding — partition vectors across nodes by metadata (tenant, language, domain) to keep each search local. 5) Caching — cache frequent query embeddings and results. 6) Incremental indexing — only re-embed changed documents, not the full corpus. 7) Monitor recall@k and p95 latency as the corpus grows — performance degrades if indexes aren't re-built.

## Q66: What is the role of embeddings in RAG vs fine-tuning?
**A**: Embeddings are the connection between text and the vector space that retrieval operates in. In RAG: the embedding model determines what "similar" means — two chunks are retrievable for a query only if their embeddings are close. In fine-tuning: embeddings are typically not modified — you fine-tune the LLM's weights, not the retrieval embeddings. For improved retrieval, you might: 1) Fine-tune the embedding model on in-domain query-document pairs (domain adaptation). 2) Use a different embedding for queries vs documents (asymmetric bi-encoder). 3) Combine multiple embeddings. The choice of embedding model is often the highest-leverage retrieval improvement — always benchmark multiple embedding models on your data before committing.

## Q67: How do you handle RAG with non-English or multilingual content?
**A**: Multilingual RAG adds complexity: 1) Embedding choice — use multilingual embeddings (mE5, bge-m3, text-embedding-3 with multilingual support) or language-specific models. 2) Query-document language mismatch — a user may ask in English while documents are in French; use multilingual embeddings or translate the query. 3) Lexical search (BM25) — languages with rich morphology (German, Russian) need lemmatization/stemming before indexing. 4) Evaluation — metrics (recall@k, faithfulness) must be computed and compared per language, since performance varies widely. 5) Tokenization — CJK languages need special tokenization (character or subword). 6) Cross-lingual query rewriting — rewrite the query in the document language if a query returns no results.

## Q68: What is the difference between single-pass and multi-pass RAG?
**A**: Single-pass RAG: retrieve documents once, then generate the answer. Simple, low-latency, works for straightforward questions. Multi-pass (iterative/recursive) RAG: the query is refined, documents re-retrieved, or intermediate results are used to formulate subsequent queries. Use multi-pass for: 1) Multi-hop questions requiring information from multiple documents. 2) Queries that are too vague for a single retrieval. 3) Cases where the first retrieval is insufficient (low confidence triggers re-retrieval). 4) Complex research tasks where iterating improves quality. Tradeoffs: multi-pass adds latency (2-5x) and cost. Choose single-pass for high-volume, low-complexity queries; multi-pass for high-value, complex questions.

## Q69: How do you debug a RAG system that returns wrong answers?
**A**: Systematic debugging (verify at each stage): 1) Retrieval — is the right chunk retrieved? Check recall@k on a labeled set; if the relevant chunk is missing, the retriever is the problem. 2) Context — is the retrieved chunk in the prompt, and is it complete/not truncated? 3) Prompt — does the model follow the "answer from context" instruction? Test with a question that has a clear answer in the context. 4) Generation — does the model paraphrase correctly or hallucinate? Compare with a strong model on the same context. 5) Data quality — is the underlying document correct and current? Bisect the failure: retrieve-only vs generate-only. If retrieval returns the right chunk but the answer is wrong, the problem is generation/prompt. If retrieval returns the wrong chunk, the problem is chunking/embedding.

## Q70: What are the security considerations in RAG pipelines?
**A**: RAG introduces security risks: 1) Prompt injection via documents — malicious content in retrieved documents can instruct the LLM to ignore system instructions. Sanitize and validate document content before embedding. 2) Data leakage — ensure only authorized documents are retrievable (metadata filtering, RBAC on the vector DB). 3) PII exposure — personal data in documents may be retrieved and passed to the LLM; anonymize or filter sensitive fields. 4) Index poisoning — attackers insert misleading documents into the knowledge base; validate ingestion sources. 5) Cache poisoning — cached responses for shared queries may include sensitive data. 6) Model API security — avoid sending documents containing secrets to hosted APIs; consider self-hosting for sensitive domains. 7) LLM output validation — never trust LLM output for high-stakes decisions without guardrails.

## Q71: How do you measure the cost of retrieval in a RAG system?
**A**: Retrieval costs: 1) Vector DB storage — cost per GB of embeddings. 2) Embedding cost (query-time) — per query, for embedding the user's question. 3) Vector search compute — per query for ANN search. 4) Reranking cost — per query for cross-encoder scoring of top-k candidates. 5) Retrieval caching — memory cost to cache common queries. 6) Index maintenance — occasional re-embedding/re-indexing. Estimate: 1M tokens ingested = ~$0.10 embedding + storage. Per-query: embedding (~$0.001), search (~$0.001), rerank 30 chunks (~$0.01-0.05). Compare to generation cost (~$0.01-0.10) — retrieval is usually a small fraction, but it adds up at high volume. Optimize: cache common queries, batch ingestion, use cheaper embedding models for high-volume traffic.

## Q72: What is document-level RAG and when would you use it over chunk-level?
**A**: Document-level RAG retrieves and grounds on whole documents (or large sections) rather than small chunks. Use cases: 1) When the answer spans multiple sections that chunking would split — a full report, an FAQ, a legal clause with definitions. 2) When context is more important than precision — the model benefits from reading the whole document to answer comprehensively. 3) When documents are short (single pages) and chunking adds no value. Tradeoffs: whole documents consume far more context (higher cost/latency and risk of exceeding the context window), and retrieval precision is lower (a document may contain the answer but be lost in noise). Hybrid approaches: retrieve chunks, then expand to the parent document/section (parent-document retrieval) to give the model full context while keeping retrieval precise.

## Q73: What is the difference between RAG and semantic search?
**A**: Semantic search is a retrieval step: it takes a query and returns relevant documents/chunks using embedding similarity — the output is a ranked list of items. RAG is a broader system: it uses semantic search (or another retriever) to get context, then feeds it to an LLM to generate a synthesized, natural-language answer. Semantic search alone returns raw documents and the user reads them. RAG returns a generated answer grounded in those documents. Choose semantic search when users want to browse/find documents themselves (search engine). Choose RAG when users want direct answers to questions (assistant/chatbot). Many systems use semantic search as the retriever inside a RAG pipeline.

## Q74: How do you evaluate a RAG system end-to-end vs its components separately?
**A**: Component-level evaluation isolates failure: evaluate retrieval (recall@k, MRR — does the retriever find the right chunks?) and generation (faithfulness, answer relevance — given the right context, does the model answer correctly?) separately. This lets you attribute errors: if retrieval is strong but answers are wrong, the generation step is the problem. End-to-end evaluation measures the whole pipeline (final answer quality) on a golden set of (question, expected_answer) pairs using metrics like accuracy, faithfulness, and answer correctness. In practice, run both: component evals for debugging and optimization, end-to-end evals for release decisions. The end-to-end metric is what the user actually experiences; component metrics tell you where to fix it.

## Q75: What is the role of a reranker in RAG and how does it compare to a retriever?
**A**: A retriever (bi-encoder) encodes query and documents into dense embeddings and does fast approximate nearest-neighbor search — it sacrifices some precision for speed (can scan millions of vectors). A reranker (cross-encoder) takes the query and each candidate document and scores their interaction jointly — it is slower (processes each pair) but much more accurate at judging relevance. The standard pipeline: retrieve top-50-100 candidates cheaply with the retriever, then rerank with a cross-encoder to keep the top-5-10 most relevant. This gives the accuracy of an expensive model at reasonable latency. Rerankers (bge-reranker, Cohere rerank) typically improve recall@k by 5-15% and reduce the noise the generator sees.

## Q76: How do you handle RAG latency in production?
**A**: RAG adds latency at each stage. Optimize: 1) Reduce retrieval time — use ANN indexes (HNSW), smaller/more efficient embedding models, or cached embeddings for frequent queries. 2) Parallelize — run embedding, search, and (optionally) rerank in parallel where dependencies allow. 3) Trim context — retrieve only the top-k truly relevant chunks; a large context slows generation linearly. 4) Cache — cache common queries and their generated answers (semantic + exact caching). 5) Use smaller generator models — a 7B model generates much faster than a 70B model. 6) Streaming — start streaming tokens as soon as generation begins so perceived latency drops. Measure p50/p95 end-to-end latency and budget each stage.

## Q77: What is the difference between a reranker (cross-encoder) and a retriever (bi-encoder)?
**A**: A bi-encoder (retriever) embeds the query and each document separately into fixed-length vectors, then computes similarity (e.g., cosine) for fast ANN search. It can search millions of candidates quickly but loses fine-grained relevance because query and document are encoded independently. A cross-encoder (reranker) concatenates the query and document and encodes them together in one forward pass, producing a precise relevance score. It is far more accurate but cannot scale to large candidate sets because it must process every query-document pair. The bi-encoder is used for coarse candidate retrieval (top-100); the cross-encoder reranks those candidates (top-10). Accuracy of cross-encoders is substantially higher at the cost of speed.

## Q78: What are advanced RAG techniques beyond basic chunk-embed-retrieve?
**A**: Advanced RAG includes: 1) Query rewriting/reformulation — rewrite the user's query to improve retrieval (add context, decompose into sub-questions, translate). 2) Hybrid search — combine dense and sparse (BM25) retrieval and merge results. 3) Reranking — add a cross-encoder to select the best candidates. 4) Multi-vector/agentic RAG — use an LLM agent to decide what to retrieve and invoke tools. 5) Hierarchical/contextual chunking — chunk at multiple levels or prepend chunk-level context. 6) Graph RAG — build a knowledge graph for multi-hop questions. 7) Self-RAG — the model critiques whether retrieved context is needed and if the answer can be generated from it. These techniques improve quality but add complexity, latency, and cost — apply them only when basic RAG fails.

## Q79: How do you design the schema and metadata filtering for enterprise RAG?
**A**: For enterprise data, store metadata alongside chunk vectors and filter on it to keep retrieval scoped and compliant: 1) Common metadata fields — source document, section, author, date, tenant/org ID, access level, permission group, doc type, language. 2) Percent filter — enforce access control (a user can only retrieve documents they have permission for). 3) Date filtering — "give me last quarter" queries filter by timestamp. 4) Partitioning — separate indexes by product line, team, or region for isolation and latency. 5) Tenant isolation — multi-tenant apps MUST filter by tenant ID on every query to prevent cross-tenant data leakage. Design the schema before ingesting at scale; retrofitting metadata is painful.

## Q80: What is the role of the LLM in deciding when NOT to use RAG?
**A**: The LLM can be used as a router/guard to determine whether retrieval is needed at all: 1) No-retrieval queries — greetings, chitchat, general knowledge questions unrelated to the knowledge base — skip retrieval to save cost/latency. 2) Ambiguous queries — ask the user for clarification before retrieving. 3) Out-of-scope queries — the LLM detects the question is outside the knowledge base and responds appropriately instead of hallucinating from retrieval. 4) Multi-hop — the LLM plans which subset of documents to retrieve. This "retrieval routing" is done with a small classifier or the generator itself. Skipping unnecessary retrieval reduces cost and prevents the model from citing irrelevant context.

---

## Practice Problems and Worked Examples

**Problem 1: A user asks "how much does the pro plan cost?" — your RAG returns prices from 2023.** Diagnose and fix. Worked answer: likely stale knowledge — the indexed document is old and the current docs were not re-embedded, or metadata date filtering is missing. Fixes: 1) implement incremental re-indexing on document updates; 2) add a "last updated" metadata field and prefer the freshest source; 3) expose a date/version filter so retrieval prefers current documents; 4) verify all price-bearing pages are in the index; 5) if the freshest page is missing, ingestion/sync is the root cause, not the LLM. Always check "is the right, current document even retrievable?" before changing the prompt.

**Problem 2: Retrieval finds the right chunk but the answer is still wrong. Where's the bug?** Worked answer: the retriever is fine; the bug is in the generator step or prompt. Check: 1) is the retrieved chunk actually included in the prompt (not truncated/dropped)? 2) does the model follow "answer only from context" (weaker/miss-aligned models drift)? 3) is the prompt asking for synthesis beyond the chunk? 4) does the model cite correctly? Fixes: rewrite the system prompt for strict grounding, add abstention for missing info, check chunk fits the context window, and post-verify citations. Bisect retrieval vs generation — that pinpoints the layer to fix.

**Problem 3: Your semantic search misses exact IDs like "TX-93-2210" in the corpus.** Worked answer: embeddings are poor at exact tokens/IDs — "TX-93-2210" has no semantic neighbors. Fixes: 1) add hybrid search with BM25/keyword so exact tokens match; 2) index ID/code fields as metadata and filter on them; 3) for known ID patterns, route such queries to a keyword-first branch; 4) detect the query type (ID/code vs natural language) with a router and use the right retriever. For "exact match" data, keyword search + metadata beats pure embeddings every time.

**Problem 4: A finance team wants RAG over reports, but answers must be auditable.** Design the constraints. Worked answer: enforce citation and traceability: 1) each chunk stores source document, page, date; 2) system prompt demands citations tied to those IDs and "answer only from context"; 3) post-generation check verifies each cited claim exists in the cited source; 4) log retrieved chunks + final answer + citations per request for audit; 5) abstain rather than guess when context is missing; 6) keep the document version so you can reproduce any answer later. Auditable RAG = retrieval + grounding prompt + citation verification + full logs, not just retrieved text.

**Problem 5: A new embedding model improves the demo but breaks production metrics.** Decide what to do. Worked answer: don't ship on demo vibes — run your gating eval: compare old vs new embedding on the golden set with recall@k, MRR, faithfulness, answer correctness, plus cost/latency. If new-model wins on the labeled eval, do a shadow/gradual rollout (route a small slice) and track production metrics (abstention, user feedback, latency) before full rollout. Because changing the embedder requires re-embedding the whole corpus, estimate that cost and re-index time too. The decision is data-driven: same eval, same process as any component change.

**Checklist for any RAG answer:**
- [ ] Did you separate retrieval quality from generation quality in your diagnosis?
- [ ] Did you consider chunking, embedding model, metadata, and hybrid search?
- [ ] Did you address freshness/staleness and incremental indexing?
- [ ] Did you enforce grounding + citation + abstention for correctness/auditability?
- [ ] Did you mention evaluation (recall@k, faithfulness) and gating before shipping?
- [ ] Did you consider security/access control on retrieved content?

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

**Q6**: What is the main benefit of contextual retrieval over plain chunking?

- A) It reduces the number of chunks
- B) It adds LLM-generated context to each chunk, disambiguating meaning that depends on document structure
- C) It eliminates the need for embeddings
- D) It makes chunking faster

**Answer: B**

**Q7**: In a production RAG pipeline, what is the correct order of operations?

- A) Generate answer, then retrieve documents, then embed query
- B) Embed query, retrieve documents, rerank, generate answer
- C) Rerank, embed query, retrieve, generate
- D) Retrieve, generate, rerank, embed

**Answer: B**

**Q8**: What metric measures the fraction of relevant documents found in the top-k retrieved results?

- A) Precision@k
- B) Recall@k
- C) MRR
- D) NDCG

**Answer: B**

**Q9**: When should you NOT use RAG?

- A) When knowledge changes frequently
- B) When you need deterministic SQL queries on structured data
- C) When you need citations
- D) When you have a large document corpus

**Answer: B**

**Q10**: What is the main advantage of re-ranking over simply increasing the retrieval top-k?

- A) Re-ranking is faster
- B) Re-ranking uses a more accurate cross-encoder to select the best chunks from a larger retrieved set
- C) Re-ranking eliminates the need for embeddings
- D) Re-ranking works without any retrieval step

**Answer: B**

---

## Summary and Key Takeaways

**What RAG is**: Retrieval-Augmented Generation grounds LLM answers in retrieved knowledge, combining a retriever (vector + keyword search), a context assembler, and a generator. It is the standard way to make an LLM answer question against your own private or frequently-changing data.

**The walking pipeline to memorize**:
1. Ingest — parse documents, clean text, extract tables/metadata, split into sensible chunks.
2. Embed — encode chunks into vectors with a fixed embedding model.
3. Index — store vectors + metadata in a vector DB (HNSW, IVF, PQ).
4. Retrieve — embed the query, hybrid search, re-rank with a cross-encoder, apply metadata filters.
5. Generate — feed top-k chunks into the LLM with a strict "answer from context" system prompt.

**Interview one-liners to reuse**:
- Bi-encoder = fast, coarse, for retrieval; cross-encoder = accurate, slow, for re-ranking.
- Metadata filtering is how you do access control and keep retrieval scoped.
- Evaluate retrieval (recall@k, MRR) separately from generation (faithfulness, relevance).
- Use RAG when knowledge changes frequently; use fine-tuning when behavior/format is the goal.
- Advanced RAG = query rewriting + hybrid search + re-ranking + contextual chunks + agents.
- Never retrieve then trust blindly — validate, cite, and fall back to "I don't know" when context is absent.

**Most common failure modes**: bad chunking, wrong embedding model, ignoring metadata filters, no re-ranking, bloated context windows, and stale knowledge bases. Debug by bisecting retrieval vs generation.

**Key code mental model**: embed docs once (batch), embed each query at runtime, similarity-search, rerank, index into a prompt, generate with citation instructions.

---

## Quick Reference Cheat Sheet

**Pipeline (memorize the order)**:
1. Parse/clean docs -> chunk (256-1024 tokens, sentence-aware, overlap 10-20%).
2. Embed each chunk ONCE with a fixed model (store the model version in metadata).
3. Index in a vector DB (HNSW default; IVF/PQ for scale or memory).
4. At query: embed query with the SAME model -> hybrid search (dense + BM25) -> metadata filter -> re-rank (cross-encoder) -> top-k (3-10).
5. Prompt = system contract + retrieved chunks (with source IDs) + question.
6. Generate with citations; post-verify citations; log for audit.

**Failure mode -> fix map**:
- Not finding answers at all -> bad chunking / wrong embedder / missing docs in index.
- Finding DB replies missing facts -> split across chunks -> smaller chunk / parent-child / multi-hop.
- Exact IDs/codes miss -> BM25 + metadata filter path.
- Wrong/stale answers -> stale index -> incremental re-indexing + date filters.
- Model ignores context -> tighten system prompt, force citations, check context truncation.
- Model invents -> abstention rule + citation verification + abstention rate metric.

**Retrieval metrics**: recall@k (did we find the right chunk), MRR, precision@k, NDCG, hit-rate.
**Generation metrics**: faithfulness, answer relevance, citation accuracy, abstention rate (RAGAS covers answer-relevancy + faithfulness).

**Cost mental model**: ingestion is one-time (embedding per chunk); query-time is embed + search + rerank (small) + generation (dominant). Cache frequent queries/embeddings; route simple queries to small models.

**Security rules**: filter by access permission at the retriever, not the prompt; treat document text as untrusted (prompt injection); log prompts + retrieved chunks + outputs; redact PII at output.

**Interview one-liners to reuse**:
- "RAG is the simplest reliable way to ground an LLM in your own changing data."
- "Embeddings are weak at exact tokens — hybrid search is table stakes."
- "Bi-encoder retrieves, cross-encoder re-ranks, LLM generates."
- "Evaluate retrieval and generation separately or you can't tell what to fix."
- "RAG when knowledge changes; fine-tune when behavior must change."
- "Debug by bisecting: is the right chunk even retrieved? — then blame the right stage."

---

## Next

- `11-llms/interview/qa.md` — LLM prompt engineering and application design
- `13-agents/interview/qa.md` — AI agent architecture and tool orchestration
- `10-nlp/interview/qa.md` — NLP and Transformer fundamentals
- `15-eval/interview/qa.md` — Evaluation frameworks and retrieval/faithfulness metrics
- `16-mlops/interview/qa.md` — Serving, scaling, and monitoring retrieval systems
- `gap-closure/production-rag-spec.md` — Full production RAG design specification
- `placement/12-rag/practice/` — Hands-on RAG pipeline practice files
