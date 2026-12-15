# AI/ML Engineer — Complete Roadmap

## Eligibility Requirements (What companies want)

| Requirement | Entry Level | Mid Level (2-4 yr) | Senior (5+ yr) |
|-------------|-------------|-------------------|-----------------|
| **Degree** | B.Tech/B.E. (CS/IT/ECE) or MCA | Same + certifications preferred | Same + publications a plus |
| **Python** | Fundamentals + NumPy/Pandas | Advanced + async | System design in Python |
| **Math** | Stats, linear algebra basics | Probability, calculus | Optimization, information theory |
| **ML Theory** | Supervised algorithms | Ensemble, feature engineering | Research paper reading |
| **DL** | Neural net basics | CNNs, RNNs, Transformers | Multi-modal, custom architectures |
| **GenAI** | Prompt engineering, LLM APIs | RAG, agents, fine-tuning | Production LLMOps |
| **System Design** | Basic scalability | ML system design | Distributed ML systems |
| **Docker/Cloud** | Docker basics | Docker + one cloud | K8s, MLOps pipelines |
| **Projects** | 1-2 ML projects | 3-5 end-to-end projects | Production deployed projects |
| **LeetCode** | 100 solved | 250 solved | 400+ solved |

---

## Where to Start — Week by Week

Your tools:
- **Placement Course**: `C:\xampp\htdocs\ai-engineering-journey\docs\courses\ai-engineering-placement\`
- **Practice Repo**: `C:\xampp\htdocs\learning-playground`

### Phase 1: Foundations (Weeks 1-4)

| Week | Topic | Placement Module | Practice File |
|------|-------|-----------------|---------------|
| 1 | Python basics + OOP | `01-python/` | `01-python/practice/basics.py` |
| 2 | Advanced Python | `01-python/` | `01-python/practice/python-advanced.py` |
| 3 | SQL + Git/Linux | `02-sql/`, `04-git-linux/` | `02-sql/practice/sql-50-queries.md` |
| 4 | DSA: Arrays, Strings, Hash Maps | `03-dsa/` | `03-dsa/practice/patterns.py` |

### Phase 2: Core ML (Weeks 5-8)

| Week | Topic | Placement Module | Practice File |
|------|-------|-----------------|---------------|
| 5 | Linear/Logistic Regression | `08-ml/` | `08-ml/practice/linear-regression.py` |
| 6 | Decision Trees, SVM | `08-ml/` | `08-ml/practice/decision-tree.py` |
| 7 | Unsupervised (K-Means, PCA) | `08-ml/` | `08-ml/practice/kmeans.py` |
| 8 | Model Evaluation + Tuning | `08-ml/` | `08-ml/practice/svm.py` |

### Phase 3: Deep Learning (Weeks 9-10)

| Week | Topic | Placement Module | Practice File |
|------|-------|-----------------|---------------|
| 9 | Neural Nets + PyTorch | `09-dl/` | `09-dl/practice/mlp.py` |
| 10 | NLP + Transformers | `10-nlp/` | `10-nlp/practice/tokenization.py` |

### Phase 4: GenAI (Weeks 11-14)

| Week | Topic | Placement Module |
|------|-------|-----------------|
| 11 | LLMs, Prompt Engineering, APIs | `11-llms-prompt-engineering/` |
| 12 | RAG + Vector Databases | `12-rag-vector-databases/` |
| 13 | AI Agents + LangGraph | `13-ai-agents-langgraph/` |
| 14 | Fine-Tuning (LoRA, QLoRA) | `14-fine-tuning-peft/` |

### Phase 5: Production + Advanced (Weeks 15-16)

| Week | Topic | Placement Module |
|------|-------|-----------------|
| 15 | MLOps, Docker, CI/CD, Eval | `16-mlops-production/`, `15-ai-evaluation-observability/` |
| 16 | AI Security, Multimodal, System Design | `17-ai-security-guardrails/`, `18-multimodal-ai-voice/`, `07-system-design/` |

### Phase 6: Trending Tools (Week 17+)

| Week | Topic | Placement Module |
|------|-------|-----------------|
| 17 | Frontier LLM APIs + Agent Platforms | `23-trending-aiml-platforms/01-` → `02-` |
| 18 | Dev Toolkits + Model Ecosystem | `23-trending-aiml-platforms/03-` → `04-` |

---

## Daily Workflow

```
Morning (1hr)   → Read 1 placement chapter + do interview Q&A
Afternoon (2hr) → Implement the code in learning-playground folder
Evening (1hr)   → Solve 2 DSA problems (LeetCode)
Night (30min)   → Review: what did I learn? Write 3 bullet points
```

## Folder-by-Folder Checklist

### `languages/python/`
- [ ] `basic.py` — variables, loops, functions, classes
- [ ] `numpy-pandas.py` — array ops, DataFrame manipulation
- [ ] `async.py` — asyncio, aiohttp basics

### `ai-ml/supervised/linear-regression/`
- [ ] Implement normal equation + gradient descent
- [ ] Add polynomial features
- [ ] Add L1/L2 regularization
- [ ] Test on a real dataset

### `ai-ml/deep-learning/ann/`
- [ ] Build a 3-layer MLP from scratch
- [ ] Implement backpropagation manually
- [ ] Convert to PyTorch `nn.Module`

### `projects/rag-chatbot/`
- [ ] Document loader + chunker
- [ ] Embedding + vector store
- [ ] Retrieval + LLM generation
- [ ] Streamlit UI

---

## Key Milestones

| Milestone | Target | Check |
|-----------|--------|-------|
| Python fundamentals done | Week 1 | Run `basic.py` without errors |
| First ML model from scratch | Week 5 | `linear-regression.ts` works |
| First PyTorch model trains | Week 9 | Loss decreases on real data |
| RAG chatbot answers questions | Week 12 | Streamlit app runs locally |
| Agent with tools + memory | Week 13 | LangGraph agent completes multi-step task |
| Deploy model with Docker | Week 15 | `docker build` succeeds |
| Capstone project live | Week 20 | Deployed to cloud |
