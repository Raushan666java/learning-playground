# AI/GenAI Engineer Interview Prep Guide

## 50 Must-Know AI Interview Questions

### LLM Basics (10 questions)

**Q1: What is an LLM?**
```
A: Large Language Model - a neural network trained on massive text data
that predicts the next word. Examples: GPT-4, Claude, Gemini.
```

**Q2: What is tokenization?**
```
A: Breaking text into tokens (words/subwords) that the model processes.
Example: "Hello world" -> ["Hello", " world"] or ["He", "llo", " world"]
```

**Q3: What is a context window?**
```
A: Maximum number of tokens an LLM can process at once.
GPT-4: 128K tokens, Claude: 200K tokens.
```

**Q4: What is temperature in LLMs?**
```
A: Controls randomness. Low (0.1) = deterministic, High (1.0) = creative.
For coding: use 0. For creative writing: use 0.7-1.0.
```

**Q5: What is the difference between GPT-3.5 and GPT-4?**
```
A: GPT-4 is more capable, handles complex reasoning better,
has larger context window, but is slower and more expensive.
```

**Q6: What is a system prompt?**
```
A: Instructions that set the AI's behavior/personality.
Example: "You are a helpful math tutor."
```

**Q7: What is hallucination in LLMs?**
```
A: When LLM generates plausible but incorrect information.
Happens because LLM predicts likely words, not factual truth.
```

**Q8: How do you reduce hallucination?**
```
A: RAG (ground in facts), lower temperature, chain-of-thought,
fact-checking, guardrails, citations.
```

**Q9: What is fine-tuning?**
```
A: Further training a pre-trained model on your specific data.
Used when prompting isn't enough and you need specialized behavior.
```

**Q10: RAG vs Fine-tuning?**
```
A: RAG = retrieve facts at inference (good for knowledge).
Fine-tuning = train model on your data (good for behavior).
Use RAG first, fine-tune only if needed.
```

---

### RAG (10 questions)

**Q11: What is RAG?**
```
A: Retrieval-Augmented Generation. Retrieve relevant documents,
then generate answer using retrieved context.
User Query -> Search Docs -> Get Relevant Chunks -> LLM -> Answer
```

**Q12: Why use RAG?**
```
A: Reduces hallucination, keeps knowledge current, cheaper than fine-tuning,
can cite sources, easier to update.
```

**Q13: What are embeddings?**
```
A: Vector representations of text that capture semantic meaning.
Similar texts have similar vectors. Used for semantic search.
```

**Q14: What is cosine similarity?**
```
A: Measures angle between two vectors. Range: -1 to 1.
1 = identical meaning, 0 = unrelated, -1 = opposite.
```

**Q15: How do you chunk documents?**
```
A: Fixed-size (500 chars), semantic (split at sentence boundaries),
recursive (split by paragraphs, then sentences, then words).
Overlap chunks by 10-20% to preserve context.
```

**Q16: What is hybrid search?**
```
A: Combining keyword search (BM25) with semantic search (embeddings).
Better than either alone. Keyword catches exact terms, semantic catches meaning.
```

**Q17: What is reranking?**
```
A: After initial retrieval, use a more powerful model to reorder results.
Improves quality. Example: Cohere Rerank, cross-encoders.
```

**Q18: What is pgvector?**
```
A: PostgreSQL extension for vector storage and search.
Lets you use familiar SQL + vector search in one database.
```

**Q19: How do you evaluate RAG?**
```
A: Faithfulness (answer grounded in context), relevance (answer addresses question),
context precision, context recall. Tools: RAGAS, DeepEval.
```

**Q20: What is self-RAG?**
```
A: Model decides when to retrieve, what to retrieve,
and whether to use retrieved context. More adaptive than standard RAG.
```

---

### AI Agents (10 questions)

**Q21: What is an AI agent?**
```
A: An LLM that can take actions, use tools, and make decisions
to accomplish a task. Not just answering questions.
```

**Q22: What is function/tool calling?**
```
A: LLM generates structured JSON to call external functions.
Example: {"name": "get_weather", "arguments": {"city": "Mumbai"}}
```

**Q23: What is the ReAct pattern?**
```
A: Reasoning + Acting loop:
Thought -> Action -> Observation -> Thought -> Action -> ...
Until task is complete.
```

**Q24: What is LangGraph?**
```
A: Framework for building AI agents as graphs.
Nodes = functions, Edges = flow, State = shared data.
```

**Q25: What is MCP?**
```
A: Model Context Protocol. Standard for connecting LLMs to tools.
Client-Server architecture. Tools, Resources, Prompts.
```

**Q26: LangChain vs LangGraph?**
```
A: LangChain = chain components together (simple).
LangGraph = build agent graphs (complex, stateful).
LangGraph is better for production agents.
```

**Q27: What is human-in-the-loop?**
```
A: Agent pauses and asks for human approval before critical actions.
Example: Before sending email, ask user to confirm.
```

**Q28: How do you handle agent errors?**
```
A: Retries with backoff, fallback tools, error logging,
graceful degradation, human escalation.
```

**Q29: What is multi-agent?**
```
A: Multiple specialized agents working together.
Example: Research agent + Writing agent + Review agent.
```

**Q30: How do you test AI agents?**
```
A: Unit tests for tools, integration tests for agent loop,
evaluation datasets, mock LLM responses, trace logging.
```

---

### System Design (10 questions)

**Q31: How would you design a chatbot?**
```
A: Frontend -> API Gateway -> Load Balancer -> Chat Service -> LLM
-> Response Cache -> Database (history)
Consider: rate limiting, auth, streaming, context management
```

**Q32: How would you design a document Q&A system?**
```
A: Upload -> Text Extraction -> Chunking -> Embedding -> Vector DB
Query -> Embed Query -> Vector Search -> Rerank -> LLM -> Answer
Consider: auth, storage, search quality, latency
```

**Q33: How would you design an AI agent system?**
```
A: User -> Agent Loop -> Tool Router -> Tools -> LLM -> Response
Consider: tool registry, memory, error handling, observability
```

**Q34: How do you handle LLM latency?**
```
A: Streaming responses, caching common queries, async processing,
smaller models for simple tasks, CDN for static assets
```

**Q35: How do you reduce LLM costs?**
```
A: Prompt caching, smaller models for simple tasks, batch processing,
prompt optimization, response caching, rate limiting
```

**Q36: How do you secure AI applications?**
```
A: Input validation, prompt injection prevention, rate limiting,
authentication, output filtering, audit logging
```

**Q37: How do you monitor AI systems?**
```
A: Log all requests/responses, track latency, monitor costs,
track error rates, user feedback, A/B testing
```

**Q38: How do you handle PII in AI?**
```
A: Data masking, anonymization, consent management,
encryption at rest/in transit, GDPR compliance
```

**Q39: How do you deploy AI applications?**
```
A: Docker containers, Kubernetes for scaling, CI/CD pipeline,
blue-green deployment, canary releases, rollback strategy
```

**Q40: How do you evaluate AI systems?**
```
A: Offline metrics (accuracy, F1), online metrics (user satisfaction),
A/B testing, human evaluation, automated benchmarks
```

---

### Coding/ML (10 questions)

**Q41: Write a function to calculate cosine similarity.**
```python
import numpy as np

def cosine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))
```

**Q42: Write a function to chunk text.**
```python
def chunk_text(text, chunk_size=500, overlap=50):
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start = end - overlap
    return chunks
```

**Q43: What is the difference between precision and recall?**
```
A: Precision = TP/(TP+FP) - of predicted positives, how many correct
Recall = TP/(TP+FN) - of actual positives, how many found
F1 = harmonic mean of precision and recall
```

**Q44: What is overfitting?**
```
A: Model learns training data too well, performs poorly on new data.
Solutions: more data, regularization, cross-validation, simpler model
```

**Q45: What is cross-validation?**
```
A: Split data into K folds, train on K-1, test on 1, repeat K times.
Gives more reliable performance estimate than single train/test split.
```

**Q46: What is feature engineering?**
```
A: Creating new features from raw data to improve model performance.
Example: Extract day-of-week from timestamp for prediction.
```

**Q47: What is the curse of dimensionality?**
```
A: As features increase, data becomes sparse, models need more data,
distances become meaningless. Solutions: PCA, feature selection.
```

**Q48: What is regularization?**
```
A: Penalty for model complexity to prevent overfitting.
L1 (Lasso): adds absolute value of coefficients
L2 (Ridge): adds squared value of coefficients
```

**Q49: What is gradient descent?**
```
A: Optimization algorithm that updates weights to minimize loss.
Learning rate controls step size. Variants: SGD, Adam, RMSprop.
```

**Q50: What is the bias-variance tradeoff?**
```
A: High bias = underfitting (too simple)
High variance = overfitting (too complex)
Goal: balanced model that generalizes well
```

---

## System Design Templates

### Template: Design an AI System

```
1. Requirements
   - Functional: What should it do?
   - Non-functional: Latency, cost, scale?

2. Architecture
   - Components (API, LLM, DB, Cache)
   - Data flow
   - API design

3. Core Logic
   - How does the AI part work?
   - Tool calling, RAG, agents?

4. Scalability
   - How to handle 10x traffic?
   - Caching, queuing, load balancing

5. Monitoring
   - What to track?
   - How to debug issues?

6. Cost
   - LLM API costs
   - Infrastructure costs
   - Optimization strategies
```

---

## Project Presentation Template

### For each project, prepare:

```
1. Problem Statement (30 seconds)
   - What problem does it solve?
   - Who is the user?

2. Architecture (1 minute)
   - Show diagram
   - Explain components
   - Why these choices?

3. Demo (2 minutes)
   - Show working application
   - Highlight key features
   - Show code (briefly)

4. Challenges (1 minute)
   - What was hard?
   - How did you solve it?
   - What would you do differently?

5. Impact (30 seconds)
   - Results, metrics
   - What you learned
```

---

## Mock Interview Schedule

### Week 16 (Days 101-107)
- Day 101: Self-practice (record yourself)
- Day 102: AI questions practice
- Day 103: System design practice
- Day 104: Project presentation practice
- Day 105: DSA practice
- Day 106: Mock interview with peer
- Day 107: Review and improve

### Week 17 (Days 108-114)
- Day 108: Online mock interview (Pramp)
- Day 109: AI system design
- Day 110: DSA + coding
- Day 111: Project deep dive
- Day 112: Behavioral questions
- Day 113: Mock interview
- Day 114: Final review

### Week 18 (Days 115-120)
- Day 115: Apply + interview
- Day 116: Apply + interview
- Day 117: Apply + interview
- Day 118: Apply + interview
- Day 119: Apply + interview
- Day 120: Review + continue
