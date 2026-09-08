# Complete Placement Preparation Guide (10-12 LPA)

> End-to-end roadmap to crack AI/ML Engineer, Backend Engineer, or Full-Stack AI Engineer roles.

---

## Phase 1: Foundation (Week 1-2)

### DSA (Daily 2 hours)
```
Day 1-3:   Arrays, Strings, Two Pointers
Day 4-6:   Sliding Window, Hash Maps
Day 7-9:   Stacks, Queues, Linked Lists
Day 10-12: Trees (BST, Traversals)
Day 13-14: Graphs (BFS, DFS)
```

**Practice files:** `03-dsa/practice/patterns.py`, `03-dsa/solutions/`

**Target:** Solve 2-3 problems daily. Start with easy, move to medium.

### Python (Daily 1 hour)
```
Day 1-3:   Basics, OOP, Decorators
Day 4-5:   Generators, Context Managers
Day 6-7:   Threading, Multiprocessing, asyncio
```

**Practice files:** `01-python/practice/basics.py`, `01-python/practice/python-advanced.py`

### SQL (Daily 1 hour)
```
Day 1-2:   SELECT, WHERE, JOINs
Day 3-4:   GROUP BY, HAVING, Subqueries
Day 5-6:   Window Functions, CTEs
Day 7:     Indexes, Query Optimization
```

**Practice file:** `02-sql/practice/sql-50-queries.md`

---

## Phase 2: Core Skills (Week 3-4)

### FastAPI (Week 3)
```
Day 1-2:   REST basics, Pydantic validation
Day 3-4:   Dependency injection, Authentication
Day 5-6:   SQLAlchemy, Async patterns
Day 7:     Testing, Error handling
```

**Practice file:** `05-fastapi/practice/crud-api.py`
**Interview Q&A:** `05-fastapi/interview/qa-deep.md`

### Docker & Cloud (Week 4)
```
Day 1-2:   Docker basics, Dockerfile, docker-compose
Day 3-4:   Kubernetes basics, Pods, Deployments, Services
Day 5-6:   AWS/Azure/GCP basics, deployment patterns
Day 7:     CI/CD pipelines
```

**Practice files:** `06-docker-k8s/practice/cloud-cheatsheet.md`
**Interview Q&A:** `06-docker-k8s/interview/qa-deep.md`, `cloud-qa.md`

---

## Phase 3: AI/ML Core (Week 5-6)

### Machine Learning (Week 5)
```
Day 1-2:   Linear/Logistic Regression
Day 3:     Decision Trees, Random Forest
Day 4:     SVM, KNN
Day 5:     K-Means, PCA
Day 6:     Model Evaluation (precision, recall, F1, AUC)
Day 7:     Hyperparameter Tuning
```

**Practice files:** `08-ml/practice/linear-regression.py`, `logistic-regression.py`, `decision-tree.py`

### Deep Learning & NLP (Week 6)
```
Day 1-2:   Neural Networks, PyTorch basics
Day 3-4:   CNN, Transfer Learning
Day 5:     RNN, LSTM
Day 6:     Transformers, Attention
Day 7:     Hugging Face, Tokenization
```

**Practice files:** `09-dl/practice/mlp.py`, `10-nlp/practice/tokenization.py`

---

## Phase 4: Modern AI (Week 7-8)

### LLMs & RAG (Week 7)
```
Day 1-2:   LLM APIs (OpenAI, Claude), Prompt Engineering
Day 3-4:   RAG pipeline (chunking, embeddings, vector DB)
Day 5:     LangChain/LlamaIndex basics
Day 6:     Evaluation (LLM-as-judge, metrics)
Day 7:     Cost optimization
```

**Practice files:** `11-llms/practice/openai-chat.py`, `12-rag/practice/basic-rag.py`

### AI Agents (Week 8)
```
Day 1-2:   Agent architectures (ReAct, tool use)
Day 3-4:   LangGraph basics, multi-agent systems
Day 5:     Memory, state management
Day 6:     Human-in-the-loop
Day 7:     Production deployment
```

**Practice file:** `13-agents/practice/react-agent.py`

---

## Phase 5: Interview Prep (Week 9-10)

### System Design (Week 9)
```
Day 1-2:   Scalability, Load Balancing, Caching
Day 3-4:   Database Design, Message Queues
Day 5:     URL Shortener, Chat System design
Day 6:     ML System Design (recommendation, search)
Day 7:     LLD patterns (Parking Lot, Rate Limiter)
```

**Practice file:** `07-system-design/practice/url-shortener.py`
**LLD Practice:** `03-dsa/practice/lld-practice.md`

### Behavioral & Resume (Week 10)
```
Day 1-2:   STAR method, common behavioral questions
Day 3:     Resume optimization, portfolio review
Day 4:     GitHub profile, project READMEs
Day 5:     LinkedIn optimization
Day 6:     Salary negotiation basics
Day 7:     Mock interview
```

---

## Phase 6: Job Applications (Week 11-12)

### Daily Routine
```
Morning (2 hours):   Apply to 5+ jobs
Afternoon (3 hours): DSA practice (2 problems)
Evening (2 hours):   Interview Q&A review
Night (1 hour):      Journal + next day planning
```

### Where to Apply
- **LinkedIn:** Apply + network with recruiters
- **Naukri:** Update profile daily
- **Indeed:** Set up job alerts
- **Wellfound:** Startups (higher equity)
- **Company careers pages:** Direct applications

### Job Links
See `job-links.md` for 14+ live openings (10-18 LPA).

---

## Interview Question Bank (By Topic)

### Python (15 questions)
1. GIL - what is it, when does it matter?
2. threading vs multiprocessing vs asyncio?
3. How do you handle race conditions?
4. What is a deadlock and how to avoid it?
5. Explain concurrent.futures module
6. Generator vs list comprehension?
7. Decorators - how do they work?
8. Context managers - why use them?
9. What is __slots__?
10. How does memory management work in Python?
11. Deep copy vs shallow copy?
12. What is the difference between == and is?
13. How do you profile Python code?
14. Explain Python's MRO (Method Resolution Order)
15. What are metaclasses?

### SQL (15 questions)
1. INNER JOIN vs LEFT JOIN vs FULL JOIN?
2. What is a window function?
3. GROUP BY vs HAVING?
4. What are CTEs and when to use them?
5. How do indexes work?
6. What is query execution order?
7. UNION vs UNION ALL?
8. What is a correlated subquery?
9. How do you optimize slow queries?
10. What are transactions and ACID?
11. What is isolation level?
12. How do you handle NULLs?
13. What is a covering index?
14. Explain normalization (1NF, 2NF, 3NF)
15. What is denormalization and when to use it?

### FastAPI (15 questions)
1. FastAPI vs Flask vs Django?
2. What is Pydantic and why use it?
3. Explain dependency injection
4. How do you handle authentication?
5. What are middleware and how do they work?
6. How do you handle file uploads?
7. What is the difference between PUT and PATCH?
8. How do you version an API?
9. How do you handle CORS?
10. What are background tasks?
11. How do you test FastAPI applications?
12. What is async/await and when to use it?
13. How do you handle WebSocket connections?
14. What are Webhooks vs Polling?
15. How do you deploy FastAPI to production?

### Docker & Kubernetes (15 questions)
1. Docker vs VM - what's the difference?
2. What is a Dockerfile and how do you optimize it?
3. Explain multi-stage builds
4. What is docker-compose?
5. What is a Pod in Kubernetes?
6. Explain Deployment vs StatefulSet
7. What is a Service and its types?
8. What is an Ingress?
9. How do you handle secrets in K8s?
10. How do you debug a failing pod?
11. What are resource limits?
12. How does K8s networking work?
13. What is Helm?
14. How do you do CI/CD with K8s?
15. How do you monitor a K8s cluster?

### Machine Learning (15 questions)
1. Bias vs Variance tradeoff?
2. What is overfitting and how to prevent it?
3. Explain precision vs recall vs F1
4. What is cross-validation?
5. How does Random Forest work?
6. What is gradient descent?
7. What is regularization (L1 vs L2)?
8. How do you handle imbalanced datasets?
9. What is feature engineering?
10. What is PCA and when to use it?
11. Explain ROC-AUC
12. What is the curse of dimensionality?
13. How does SVM work?
14. What is ensemble learning?
15. How do you select features?

### LLMs & RAG (15 questions)
1. What is a Transformer architecture?
2. Explain self-attention mechanism
3. What is the difference between GPT and BERT?
4. How does RAG work?
5. What is chunking and why does it matter?
6. Explain embedding models
7. What is vector database and why use it?
8. How do you evaluate LLM outputs?
9. What is prompt engineering?
10. Explain few-shot vs zero-shot
11. What is fine-tuning vs RAG?
12. What is LoRA and when to use it?
13. How do you handle LLM hallucinations?
14. What is RLHF?
15. How do you optimize LLM costs?

### AI Agents (10 questions)
1. What is an AI agent?
2. Explain ReAct pattern
3. What is tool use / function calling?
4. How does LangGraph work?
5. What is multi-agent system?
6. How do you handle agent memory?
7. What is human-in-the-loop?
8. How do you evaluate agents?
9. What are failure modes of agents?
10. How do you deploy agents to production?

---

## Mock Interview Schedule

### Week 11
```
Day 1: DSA mock (2 problems, 45 min each)
Day 2: Python + SQL mock (15 questions each)
Day 3: System design mock (1 problem, 45 min)
Day 4: FastAPI + Docker mock (15 questions each)
Day 5: ML + LLM mock (15 questions each)
Day 6: Behavioral mock (5 questions, STAR method)
Day 7: Review all weak areas
```

### Week 12
```
Day 1: Full mock interview (DSA + Technical + Behavioral)
Day 2: Company-specific prep (research target companies)
Day 3: Resume + portfolio final review
Day 4: Apply to 10+ jobs
Day 5: Follow up on applications
Day 6: Mock interview with friend
Day 7: Rest + confidence building
```

---

## Resume Template

```
[NAME]
[Email] | [Phone] | [LinkedIn] | [GitHub]

EXPERIENCE
[Role] @ [Company] | [Dates]
- Built [what] using [tech stack], achieving [result with metric]
- Implemented [feature] that improved [metric] by [X%]
- Designed [system] handling [scale] requests/day

EDUCATION
[Degree] in [Major] | [College] | [Year]
- Relevant coursework: AI/ML, Data Structures, Algorithms

PROJECTS
[Project Name] | [Tech Stack]
- [One line description of what it does]
- [Key technical achievement]
- [Link to GitHub/Live Demo]

SKILLS
Languages: Python, SQL, JavaScript
Frameworks: FastAPI, React, PyTorch
Tools: Docker, Kubernetes, AWS, Git
AI/ML: LLMs, RAG, Fine-tuning, Prompt Engineering
```

---

## Checklist Before Interview

- [ ] Resume updated with metrics and results
- [ ] GitHub profile has 3+ AI projects with READMEs
- [ ] Solved 100+ DSA problems (50 easy, 40 medium, 10 hard)
- [ ] Can explain every project in 2 minutes
- [ ] Practiced 100+ interview questions
- [ ] Done 3+ mock interviews
- [ ] Applied to 30+ jobs
- [ ] Have 3+ interview-ready stories (STAR format)
- [ ] Can design a system in 45 minutes
- [ ] Know salary range for target roles (10-12 LPA)
