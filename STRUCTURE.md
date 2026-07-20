# Full Placement Course — Folder Structure

## Repository Layout

```
ai-engineering-journey/          ← Course content (theory, chapters, code examples)
│
└── docs/courses/ai-engineering-placement/
    ├── index.md                 ← Master course index with roadmap
    ├── 00-core-computer-science/
    ├── 01-python-programming/
    ├── 02-sql-and-databases/
    ├── 03-data-structures-algorithms/
    ├── 04-git-linux-cli/
    ├── 05-fastapi-backend/
    ├── 06-docker-kubernetes-cloud/
    ├── 07-system-design/
    ├── 08-machine-learning/
    ├── 09-deep-learning-pytorch/
    ├── 10-nlp-transformers/
    ├── 11-llms-prompt-engineering/
    ├── 12-rag-vector-databases/
    ├── 13-ai-agents-langgraph/
    ├── 14-fine-tuning-peft/
    ├── 15-ai-evaluation-observability/
    ├── 16-mlops-production/
    ├── 17-ai-security-guardrails/
    ├── 18-multimodal-ai-voice/
    ├── 19-capstone-projects/
    ├── 20-portfolio-branding/
    ├── 21-interview-preparation/
    ├── 22-advanced-ai-agents/
    └── 23-trending-aiml-platforms/

learning-playground/              ← Hands-on practice (code you write)
│
├── ROADMAP.md                   ← Week-by-week guide (START HERE)
├── STRUCTURE.md                 ← This file
├── README.md
├── .gitignore
│
├── languages/                   ← Language fundamentals
│   ├── python/
│   │   └── basic.py
│   ├── sql/
│   │   └── (empty — add your SQL scripts)
│   └── typescript/
│       └── (empty — add your TS code)
│
├── dsa/                         ← Data Structures & Algorithms
│   ├── arrays/
│   ├── strings/
│   ├── sliding-window/
│   ├── stacks-queues/
│   ├── linked-lists/
│   ├── trees/
│   ├── graphs/
│   ├── dynamic-programming/
│   ├── greedy/
│   ├── backtracking/
│   └── leetcode/
│
├── ai-ml/                       ← AI/ML implementation scratch
│   ├── supervised/
│   │   ├── linear-regression/
│   │   │   └── linear-regression.ts
│   │   ├── logistic-regression/
│   │   ├── decision-trees/
│   │   ├── svm/
│   │   └── ensemble/
│   ├── unsupervised/
│   │   ├── kmeans/
│   │   ├── dbscan/
│   │   └── pca/
│   ├── deep-learning/
│   │   ├── ann/
│   │   ├── cnn/
│   │   ├── rnn/
│   │   └── transformers/
│   ├── gen-ai/
│   ├── nlp/
│   ├── datasets/
│   └── netbooks/
│
├── devops-mlops/                ← DevOps, MLOps, cloud
│   ├── docker/
│   ├── ci-cd/
│   ├── cloud/
│   └── mlflow/
│
├── system-design/               ← System design practice
│   ├── high-level/
│   ├── low-level/
│   ├── case-studies/
│   └── diagrams/
│
├── projects/                    ← Capstone projects
│   ├── api-fastapi/
│   ├── ml-pipeline/
│   ├── rag-chatbot/
│   └── fullstack-app/
│
├── notes/                       ← Study notes & cheatsheets
│   ├── cheatsheets/
│   └── interview-questions/
│
├── template/                    ← Project templates
│   ├── python-base/
│   └── ts-node-base/
│
├── scripts/                     ← Automation helpers
│   ├── helpers.ts
│   └── setup.ps1
│
└── .github/
    └── workflows/
```

---

## Module-by-Module Mapping (Placement Course → Playground)

### 00 — Core Computer Science (5 chapters)

| Chapter | File | Playground Cross-Ref |
|---------|------|---------------------|
| 01 | `00-core-computer-science/01-computer-networks.md` | `system-design/` |
| 02 | `00-core-computer-science/02-operating-systems.md` | — |
| 03 | `00-core-computer-science/03-database-internals.md` | `languages/sql/` |
| 04 | `00-core-computer-science/04-computer-architecture.md` | — |
| 05 | `00-core-computer-science/05-oop-design-patterns.md` | `template/ts-node-base/` |

### 01 — Python for AI (14 chapters)

| # | File | Playground Folder |
|---|------|------------------|
| 01 | `01-python-programming/01-python-basics.md` | `languages/python/basic.py` |
| 02 | `01-python-programming/02-control-flow.md` | `languages/python/` |
| 03 | `01-python-programming/03-strings-and-formatting.md` | `languages/python/` |
| 04 | `01-python-programming/04-collections.md` | `languages/python/` |
| 05 | `01-python-programming/05-functions.md` | `languages/python/` |
| 06 | `01-python-programming/06-modules-and-packages.md` | `languages/python/` |
| 07 | `01-python-programming/07-file-io-and-exceptions.md` | `languages/python/` |
| 08 | `01-python-programming/08-oop-in-python.md` | `languages/python/` |
| 09 | `01-python-programming/09-decorators-and-generators.md` | `languages/python/` |
| 10 | `01-python-programming/10-concurrency.md` | `languages/python/` |
| 11 | `01-python-programming/11-numpy-fundamentals.md` | `ai-ml/datasets/` |
| 12 | `01-python-programming/12-pandas-basics.md` | `ai-ml/datasets/` |
| 13 | `01-python-programming/13-pandas-advanced.md` | `ai-ml/datasets/` |
| 14 | `01-python-programming/14-data-visualization.md` | `ai-ml/datasets/` |

### 02 — SQL & Databases (10 chapters)

| # | File | Playground Folder |
|---|------|------------------|
| 01 | `02-sql-and-databases/01-sql-basics.md` | `languages/sql/` |
| 02 | `02-sql-and-databases/02-aggregate-functions.md` | `languages/sql/` |
| 03 | `02-sql-and-databases/03-joins.md` | `languages/sql/` |
| 04 | `02-sql-and-databases/04-subqueries-and-ctes.md` | `languages/sql/` |
| 05 | `02-sql-and-databases/05-window-functions.md` | `languages/sql/` |
| 06 | `02-sql-and-databases/06-set-operations.md` | `languages/sql/` |
| 07 | `02-sql-and-databases/07-indexes-and-performance.md` | `languages/sql/` |
| 08 | `02-sql-and-databases/08-database-design.md` | `languages/sql/` |
| 09 | `02-sql-and-databases/09-transactions-and-acid.md` | `languages/sql/` |
| 10 | `02-sql-and-databases/10-postgresql-advanced.md` | `languages/sql/` |

### 03 — Data Structures & Algorithms (18 chapters)

| # | File | Playground Folder |
|---|------|------------------|
| 01 | `03-data-structures-algorithms/01-time-and-space-complexity.md` | `dsa/` |
| 02 | `03-data-structures-algorithms/02-arrays.md` | `dsa/arrays/` |
| 03 | `03-data-structures-algorithms/03-strings.md` | `dsa/strings/` |
| 04 | `03-data-structures-algorithms/04-sliding-window.md` | `dsa/sliding-window/` |
| 05 | `03-data-structures-algorithms/05-two-pointers.md` | `dsa/` |
| 06 | `03-data-structures-algorithms/06-hash-maps-and-sets.md` | `dsa/` |
| 07 | `03-data-structures-algorithms/07-linked-lists.md` | `dsa/linked-lists/` |
| 08 | `03-data-structures-algorithms/08-stacks-and-queues.md` | `dsa/stacks-queues/` |
| 09 | `03-data-structures-algorithms/09-binary-trees.md` | `dsa/trees/` |
| 10 | `03-data-structures-algorithms/10-binary-search-trees.md` | `dsa/trees/` |
| 11 | `03-data-structures-algorithms/11-heaps-and-tries.md` | `dsa/trees/` |
| 12 | `03-data-structures-algorithms/12-graphs-bfs-dfs.md` | `dsa/graphs/` |
| 13 | `03-data-structures-algorithms/13-graphs-shortest-path.md` | `dsa/graphs/` |
| 14 | `03-data-structures-algorithms/14-graphs-topological-sort.md` | `dsa/graphs/` |
| 15 | `03-data-structures-algorithms/15-dynamic-programming-1d.md` | `dsa/dynamic-programming/` |
| 16 | `03-data-structures-algorithms/16-dynamic-programming-2d.md` | `dsa/dynamic-programming/` |
| 17 | `03-data-structures-algorithms/17-backtracking.md` | `dsa/backtracking/` |
| 18 | `03-data-structures-algorithms/18-bit-manipulation-and-math.md` | `dsa/` |

### 04 — Git, Linux & CLI (6 chapters)

| # | File | Playground Folder |
|---|------|------------------|
| 01 | `04-git-linux-cli/01-git-basics.md` | `scripts/` |
| 02 | `04-git-linux-cli/02-git-branching.md` | `scripts/` |
| 03 | `04-git-linux-cli/03-git-workflow.md` | `scripts/` |
| 04 | `04-git-linux-cli/04-linux-commands.md` | `scripts/` |
| 05 | `04-git-linux-cli/05-bash-scripting.md` | `scripts/setup.ps1` |
| 06 | `04-git-linux-cli/06-networking-and-security.md` | — |

### 05 — FastAPI & Backend (10 chapters)

| # | File | Playground Folder |
|---|------|------------------|
| 01 | `05-fastapi-backend/01-rest-api-fundamentals.md` | `projects/api-fastapi/` |
| 02 | `05-fastapi-backend/02-fastapi-basics.md` | `projects/api-fastapi/` |
| 03 | `05-fastapi-backend/03-pydantic-and-validation.md` | `projects/api-fastapi/` |
| 04 | `05-fastapi-backend/04-dependency-injection.md` | `projects/api-fastapi/` |
| 05 | `05-fastapi-backend/05-authentication-and-authz.md` | `projects/api-fastapi/` |
| 06 | `05-fastapi-backend/06-database-with-sqlalchemy.md` | `projects/api-fastapi/` |
| 07 | `05-fastapi-backend/07-async-patterns.md` | `projects/api-fastapi/` |
| 08 | `05-fastapi-backend/08-testing-fastapi.md` | `projects/api-fastapi/` |
| 09 | `05-fastapi-backend/09-error-handling-and-logging.md` | `projects/api-fastapi/` |
| 10 | `05-fastapi-backend/10-api-deployment.md` | `projects/api-fastapi/` |

### 06 — Docker, K8s & Cloud (10 chapters)

| # | File | Playground Folder |
|---|------|------------------|
| 01 | `06-docker-kubernetes-cloud/01-docker-basics.md` | `devops-mlops/docker/` |
| 02 | `06-docker-kubernetes-cloud/02-docker-compose.md` | `devops-mlops/docker/` |
| 03 | `06-docker-kubernetes-cloud/03-docker-best-practices.md` | `devops-mlops/docker/` |
| 04 | `06-docker-kubernetes-cloud/04-kubernetes-basics.md` | `devops-mlops/` |
| 05 | `06-docker-kubernetes-cloud/05-kubernetes-config.md` | `devops-mlops/` |
| 06 | `06-docker-kubernetes-cloud/06-kubernetes-scaling.md` | `devops-mlops/` |
| 07 | `06-docker-kubernetes-cloud/07-aws-fundamentals.md` | `devops-mlops/cloud/` |
| 08 | `06-docker-kubernetes-cloud/08-aws-containers.md` | `devops-mlops/cloud/` |
| 09 | `06-docker-kubernetes-cloud/09-azure-and-gcp-basics.md` | `devops-mlops/cloud/` |
| 10 | `06-docker-kubernetes-cloud/10-ci-cd-pipelines.md` | `devops-mlops/ci-cd/` |

### 07 — System Design (12 chapters)

| # | File | Playground Folder |
|---|------|------------------|
| 01 | `07-system-design/01-scalability-fundamentals.md` | `system-design/high-level/` |
| 02 | `07-system-design/02-microservices-architecture.md` | `system-design/high-level/` |
| 03 | `07-system-design/03-message-queues.md` | `system-design/low-level/` |
| 04 | `07-system-design/04-caching-strategies.md` | `system-design/low-level/` |
| 05 | `07-system-design/05-database-scaling.md` | `system-design/high-level/` |
| 06 | `07-system-design/06-cap-and-consistency.md` | `system-design/diagrams/` |
| 07 | `07-system-design/07-api-design-patterns.md` | `system-design/low-level/` |
| 08 | `07-system-design/08-rate-limiting-and-idempotency.md` | `system-design/low-level/` |
| 09 | `07-system-design/09-monitoring-and-observability.md` | `system-design/` |
| 10 | `07-system-design/10-design-url-shortener.md` | `system-design/case-studies/` |
| 11 | `07-system-design/11-design-chatgpt.md` | `system-design/case-studies/` |
| 12 | `07-system-design/12-design-whatsapp.md` | `system-design/case-studies/` |

### 08 — Machine Learning (10 chapters)

| # | File | Playground Folder |
|---|------|------------------|
| 01 | `08-machine-learning/01-ml-fundamentals.md` | `ai-ml/datasets/` |
| 02 | `08-machine-learning/02-linear-regression.md` | `ai-ml/supervised/linear-regression/` |
| 03 | `08-machine-learning/03-logistic-regression.md` | `ai-ml/supervised/logistic-regression/` |
| 04 | `08-machine-learning/04-decision-trees-and-rf.md` | `ai-ml/supervised/decision-trees/` |
| 05 | `08-machine-learning/05-svm-and-kernel-methods.md` | `ai-ml/supervised/svm/` |
| 06 | `08-machine-learning/06-ensemble-methods.md` | `ai-ml/supervised/ensemble/` |
| 07 | `08-machine-learning/07-unsupervised-learning.md` | `ai-ml/unsupervised/kmeans/` |
| 08 | `08-machine-learning/08-dimensionality-reduction.md` | `ai-ml/unsupervised/pca/` |
| 09 | `08-machine-learning/09-model-evaluation.md` | `ai-ml/` |
| 10 | `08-machine-learning/10-hyperparameter-tuning.md` | `ai-ml/` |

### 09 — Deep Learning / PyTorch (10 chapters)

| # | File | Playground Folder |
|---|------|------------------|
| 01 | `09-deep-learning-pytorch/01-neural-networks-basics.md` | `ai-ml/deep-learning/ann/` |
| 02 | `09-deep-learning-pytorch/02-pytorch-tensors.md` | `ai-ml/deep-learning/ann/` |
| 03 | `09-deep-learning-pytorch/03-pytorch-nn-module.md` | `ai-ml/deep-learning/ann/` |
| 04 | `09-deep-learning-pytorch/04-cnn-fundamentals.md` | `ai-ml/deep-learning/cnn/` |
| 05 | `09-deep-learning-pytorch/05-advanced-cnn.md` | `ai-ml/deep-learning/cnn/` |
| 06 | `09-deep-learning-pytorch/06-transfer-learning.md` | `ai-ml/deep-learning/cnn/` |
| 07 | `09-deep-learning-pytorch/07-rnn-and-lstm.md` | `ai-ml/deep-learning/rnn/` |
| 08 | `09-deep-learning-pytorch/08-training-pipelines.md` | `ai-ml/deep-learning/` |
| 09 | `09-deep-learning-pytorch/09-model-deployment.md` | `projects/ml-pipeline/` |
| 10 | `09-deep-learning-pytorch/10-deployment-best-practices.md` | `projects/ml-pipeline/` |

### 10 — NLP & Transformers (8 chapters)

| # | File | Playground Folder |
|---|------|------------------|
| 01 | `10-nlp-transformers/01-text-preprocessing.md` | `ai-ml/nlp/` |
| 02 | `10-nlp-transformers/02-word-embeddings.md` | `ai-ml/nlp/` |
| 03 | `10-nlp-transformers/03-sequence-models.md` | `ai-ml/nlp/` |
| 04 | `10-nlp-transformers/04-attention-mechanism.md` | `ai-ml/deep-learning/transformers/` |
| 05 | `10-nlp-transformers/05-transformer-architecture.md` | `ai-ml/deep-learning/transformers/` |
| 06 | `10-nlp-transformers/06-bert-and-fine-tuning.md` | `ai-ml/nlp/` |
| 07 | `10-nlp-transformers/07-hugging-face-ecosystem.md` | `ai-ml/gen-ai/` |
| 08 | `10-nlp-transformers/08-nlp-applications.md` | `projects/rag-chatbot/` |

### 11 — LLMs & Prompt Engineering (8 chapters)

| # | File | Playground Folder |
|---|------|------------------|
| 01 | `11-llms-prompt-engineering/01-foundation-models-overview.md` | `ai-ml/gen-ai/` |
| 02 | `11-llms-prompt-engineering/02-llm-apis.md` | `ai-ml/gen-ai/` |
| 03 | `11-llms-prompt-engineering/03-zero-shot-and-few-shot.md` | `ai-ml/gen-ai/` |
| 04 | `11-llms-prompt-engineering/04-chain-of-thought.md` | `ai-ml/gen-ai/` |
| 05 | `11-llms-prompt-engineering/05-structured-output.md` | `ai-ml/gen-ai/` |
| 06 | `11-llms-prompt-engineering/06-context-management.md` | `ai-ml/gen-ai/` |
| 07 | `11-llms-prompt-engineering/07-llm-evaluation.md` | `ai-ml/gen-ai/` |
| 08 | `11-llms-prompt-engineering/08-cost-and-latency-optimization.md` | `ai-ml/gen-ai/` |

### 12 — RAG & Vector Databases (10 chapters)

| # | File | Playground Folder |
|---|------|------------------|
| 01 | `12-rag-vector-databases/01-introduction-to-rag.md` | `projects/rag-chatbot/` |
| 02 | `12-rag-vector-databases/02-embedding-models.md` | `projects/rag-chatbot/` |
| 03 | `12-rag-vector-databases/03-vector-database-basics.md` | `projects/rag-chatbot/` |
| 04 | `12-rag-vector-databases/04-chunking-strategies.md` | `projects/rag-chatbot/` |
| 05 | `12-rag-vector-databases/05-document-retrieval.md` | `projects/rag-chatbot/` |
| 06 | `12-rag-vector-databases/06-rag-pipeline-design.md` | `projects/rag-chatbot/` |
| 07 | `12-rag-vector-databases/07-advanced-rag-techniques.md` | `projects/rag-chatbot/` |
| 08 | `12-rag-vector-databases/08-rag-evaluation.md` | `projects/rag-chatbot/` |
| 09 | `12-rag-vector-databases/09-production-rag-systems.md` | `projects/rag-chatbot/` |
| 10 | `12-rag-vector-databases/10-hybrid-search-and-reranking.md` | `projects/rag-chatbot/` |

### 13 — AI Agents & LangGraph (10 chapters)

| # | File | Playground Folder |
|---|------|------------------|
| 01 | `13-ai-agents-langgraph/01-introduction-to-ai-agents.md` | `ai-ml/gen-ai/` |
| 02 | `13-ai-agents-langgraph/02-agent-architectures.md` | `ai-ml/gen-ai/` |
| 03 | `13-ai-agents-langgraph/03-langgraph-basics.md` | `ai-ml/gen-ai/` |
| 04 | `13-ai-agents-langgraph/04-tool-use-and-function-calling.md` | `ai-ml/gen-ai/` |
| 05 | `13-ai-agents-langgraph/05-memory-and-state.md` | `ai-ml/gen-ai/` |
| 06 | `13-ai-agents-langgraph/06-multi-agent-systems.md` | `ai-ml/gen-ai/` |
| 07 | `13-ai-agents-langgraph/07-human-in-the-loop.md` | `ai-ml/gen-ai/` |
| 08 | `13-ai-agents-langgraph/08-agent-observability.md` | `ai-ml/gen-ai/` |
| 09 | `13-ai-agents-langgraph/09-production-agents.md` | `projects/rag-chatbot/` |
| 10 | `13-ai-agents-langgraph/10-advanced-agent-patterns.md` | `ai-ml/gen-ai/` |

### 14 — Fine-Tuning & PEFT (8 chapters)

| # | File | Playground Folder |
|---|------|------------------|
| 01 | `14-fine-tuning-peft/01-when-to-fine-tune.md` | `ai-ml/gen-ai/` |
| 02 | `14-fine-tuning-peft/02-full-fine-tuning.md` | `ai-ml/gen-ai/` |
| 03 | `14-fine-tuning-peft/03-lora-theory.md` | `ai-ml/gen-ai/` |
| 04 | `14-fine-tuning-peft/04-lora-implementation.md` | `ai-ml/gen-ai/` |
| 05 | `14-fine-tuning-peft/05-qlora-and-quantization.md` | `ai-ml/gen-ai/` |
| 06 | `14-fine-tuning-peft/06-instruction-tuning.md` | `ai-ml/gen-ai/` |
| 07 | `14-fine-tuning-peft/07-dpo-and-preference-tuning.md` | `ai-ml/gen-ai/` |
| 08 | `14-fine-tuning-peft/08-evaluating-fine-tuned-models.md` | `ai-ml/gen-ai/` |

### 15 — AI Eval & Observability (6 chapters)

| # | File | Playground Folder |
|---|------|------------------|
| 01 | `15-ai-evaluation-observability/01-evaluation-metrics.md` | `notes/cheatsheets/` |
| 02 | `15-ai-evaluation-observability/02-llm-as-judge.md` | `notes/cheatsheets/` |
| 03 | `15-ai-evaluation-observability/03-evaluation-datasets.md` | `ai-ml/datasets/` |
| 04 | `15-ai-evaluation-observability/04-observability-tools.md` | `devops-mlops/mlflow/` |
| 05 | `15-ai-evaluation-observability/05-tracing-and-monitoring.md` | `devops-mlops/mlflow/` |
| 06 | `15-ai-evaluation-observability/06-alerting-and-incident-response.md` | — |

### 16 — MLOps & Production (8 chapters)

| # | File | Playground Folder |
|---|------|------------------|
| 01 | `16-mlops-production/01-experiment-tracking.md` | `devops-mlops/mlflow/` |
| 02 | `16-mlops-production/02-prompt-versioning.md` | `devops-mlops/` |
| 03 | `16-mlops-production/03-data-versioning.md` | `devops-mlops/` |
| 04 | `16-mlops-production/04-ci-cd-for-ai.md` | `devops-mlops/ci-cd/` |
| 05 | `16-mlops-production/05-model-serving.md` | `devops-mlops/docker/` |
| 06 | `16-mlops-production/06-drift-monitoring.md` | `devops-mlops/mlflow/` |
| 07 | `16-mlops-production/07-cost-management.md` | `devops-mlops/` |
| 08 | `16-mlops-production/08-incident-response.md` | — |

### 17 — AI Security & Guardrails (6 chapters)

| # | File | Playground Folder |
|---|------|------------------|
| 01 | `17-ai-security-guardrails/01-threat-landscape.md` | `notes/cheatsheets/` |
| 02 | `17-ai-security-guardrails/02-prompt-injection-defense.md` | `notes/cheatsheets/` |
| 03 | `17-ai-security-guardrails/03-content-filtering.md` | `notes/cheatsheets/` |
| 04 | `17-ai-security-guardrails/04-guardrails-frameworks.md` | `notes/cheatsheets/` |
| 05 | `17-ai-security-guardrails/05-secret-and-key-management.md` | `notes/cheatsheets/` |
| 06 | `17-ai-security-guardrails/06-compliance-and-ethics.md` | `notes/cheatsheets/` |

### 18 — Multimodal AI & Voice (6 chapters)

| # | File | Playground Folder |
|---|------|------------------|
| 01 | `18-multimodal-ai-voice/01-computer-vision-basics.md` | `ai-ml/deep-learning/cnn/` |
| 02 | `18-multimodal-ai-voice/02-object-detection.md` | `ai-ml/deep-learning/cnn/` |
| 03 | `18-multimodal-ai-voice/03-image-segmentation.md` | `ai-ml/` |
| 04 | `18-multimodal-ai-voice/04-ocr-and-document-ai.md` | `projects/rag-chatbot/` |
| 05 | `18-multimodal-ai-voice/05-speech-to-text.md` | `ai-ml/` |
| 06 | `18-multimodal-ai-voice/06-voice-agents.md` | `projects/fullstack-app/` |

### 19 — Capstone Projects (5 chapters)

| # | File | Playground Folder |
|---|------|------------------|
| 01 | `19-capstone-projects/01-house-price-prediction-api.md` | `projects/api-fastapi/` |
| 02 | `19-capstone-projects/02-resume-ats-analyzer.md` | `projects/ml-pipeline/` |
| 03 | `19-capstone-projects/03-enterprise-rag-platform.md` | `projects/rag-chatbot/` |
| 04 | `19-capstone-projects/04-multi-agent-support-system.md` | `projects/fullstack-app/` |
| 05 | `19-capstone-projects/05-full-ai-saas-platform.md` | `projects/fullstack-app/` |

### 20 — Portfolio & Branding (6 chapters)

| # | File | Notes |
|---|------|-------|
| 01 | `20-portfolio-branding/01-github-profile-optimization.md` | Apply to `https://github.com/Raushan666java` |
| 02 | `20-portfolio-branding/02-repository-structure.md` | Use `template/` as reference |
| 03 | `20-portfolio-branding/03-technical-blogging.md` | `notes/` for drafts |
| 04 | `20-portfolio-branding/04-linkedin-optimization.md` | — |
| 05 | `20-portfolio-branding/05-open-source-contribution.md` | — |
| 06 | `20-portfolio-branding/06-portfolio-website.md` | `projects/fullstack-app/` |

### 21 — Interview Preparation (19 chapters)

| # | File | Playground Folder |
|---|------|------------------|
| 01 | `21-interview-preparation/01-dsa-patterns-mastery.md` | `dsa/leetcode/` |
| 02 | `21-interview-preparation/02-sql-problem-bank.md` | `languages/sql/` |
| 03 | `21-interview-preparation/03-backend-coding-interview.md` | `projects/api-fastapi/` |
| 04 | `21-interview-preparation/04-ml-foundations-interview.md` | `notes/interview-questions/` |
| 05 | `21-interview-preparation/05-deep-learning-interview.md` | `notes/interview-questions/` |
| 06 | `21-interview-preparation/06-llm-and-rag-interview.md` | `notes/interview-questions/` |
| 07 | `21-interview-preparation/07-ai-agents-interview.md` | `notes/interview-questions/` |
| 08 | `21-interview-preparation/08-system-design-interview.md` | `system-design/case-studies/` |
| 09 | `21-interview-preparation/09-behavioral-star-interview.md` | `notes/interview-questions/` |
| 10 | `21-interview-preparation/10-resume-and-portfolio-review.md` | — |
| 11 | `21-interview-preparation/11-salary-negotiation.md` | — |
| 12 | `21-interview-preparation/12-mock-interview-simulations.md` | `notes/interview-questions/` |
| 13 | `21-interview-preparation/13-math-and-probability-interview.md` | `notes/cheatsheets/` |
| 14 | `21-interview-preparation/14-ml-system-design-interview.md` | `system-design/case-studies/` |
| 15 | `21-interview-preparation/15-faang-company-deep-dives.md` | `notes/interview-questions/` |
| 16 | `21-interview-preparation/16-dsa-problem-bank.md` | `dsa/leetcode/` |
| 17 | `21-interview-preparation/17-ood-design.md` | `system-design/low-level/` |
| 18 | `21-interview-preparation/18-debugging-code-review.md` | — |
| 19 | `21-interview-preparation/19-ai-assisted-coding.md` | — |

### 22 — Advanced AI Agents (10 chapters)

| # | File | Summary |
|---|------|---------|
| 01 | `22-advanced-ai-agents/01-agent-fundamentals-harness.md` | Agent = LLM + Context + Tools + Harness |
| 02 | `22-advanced-ai-agents/02-context-engineering.md` | KV cache, prompt optimization, injection defense |
| 03 | `22-advanced-ai-agents/03-user-memory-knowledge-bases.md` | Memory systems, Agentic RAG, GraphRAG |
| 04 | `22-advanced-ai-agents/04-mcp-protocol-tools.md` | MCP server/client, event-driven agents |
| 05 | `22-advanced-ai-agents/05-coding-agents.md` | Code gen, self-healing, proposer-reviewer |
| 06 | `22-advanced-ai-agents/06-agent-evaluation.md` | SWE-bench, GAIA, ELO, cost analysis |
| 07 | `22-advanced-ai-agents/07-model-post-training.md` | SFT vs RL, DAPO, RLHF |
| 08 | `22-advanced-ai-agents/08-agent-self-evolution.md` | Learning from experience, tool discovery |
| 09 | `22-advanced-ai-agents/09-multimodal-real-time-agents.md` | Voice, Computer Use, streaming |
| 10 | `22-advanced-ai-agents/10-advanced-multi-agent-collaboration.md` | Topologies, agent society, failure modes |

### 23 — Trending AI/ML Platforms & Tools (4 chapters)

| # | File | Summary |
|---|------|---------|
| 01 | `23-trending-aiml-platforms/01-frontier-llm-apis-providers.md` | DeepSeek, Gemini, Mistral, Together, Groq, cross-provider router |
| 02 | `23-trending-aiml-platforms/02-agent-platforms-harness-orchestration.md` | OpenClaw, Hermes, Paperclip, Dify, CrewAI, AutoGen |
| 03 | `23-trending-aiml-platforms/03-ai-developer-toolkits-workflows.md` | Claude Code, Codex CLI, n8n, Activepieces, Vercel AI SDK |
| 04 | `23-trending-aiml-platforms/04-model-ecosystem-deployment-hub.md` | Hugging Face, Ollama, vLLM, Unsloth, selection matrix |

---

## Quick Stats

| Metric | Count |
|--------|-------|
| **Modules** | 24 |
| **Total Chapters** | 224 |
| **Total Q&A** | ~2,440 |
| **Playground Folders** | 48 |
| **DSA Topics** | 11 |
| **ML Topics** | 12 |
| **Project Scaffolds** | 6 |
| **System Design Areas** | 4 |
| **Languages** | 3 |

## How to Use This Structure

1. Start with `ROADMAP.md` for the week-by-week plan
2. Read a chapter from the placement course (`ai-engineering-journey/docs/courses/ai-engineering-placement/`)
3. Implement the code in the corresponding playground folder (`learning-playground/`)
4. Solve DSA problems daily in `dsa/leetcode/`
5. Build projects in `projects/` after each phase
6. Review interview questions in `notes/interview-questions/`
