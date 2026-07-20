# AI Engineer — Daily Study Plan (300 Days)

**4 hours/day · 6 days/week · 24 modules · 224 chapters · 2,440 Q&A**

---

## How Each Day Works

```
Morning  (1hr)  → Theory: Read 1 chapter, review Q&A
Afternoon(2hr)  → Code: Write practice code in placement/ folder
Evening (1hr)   → DSA: Solve 1-2 problems (LeetCode)
Night   (30min) → Log: Fill daily journal, update tracker
```

## Daily Log Template

Copy `tracker/daily-log-template.md` → `journals/YYYY-MM-DD.md` each morning.

```powershell
Copy-Item tracker/daily-log-template.md journals/2026-07-20.md
```

---

# PHASE 1: FOUNDATIONS (Days 01–90)

---

## Month 1: Core CS + Python (Days 1–30)

### Week 1: Computer Networks + OS (Days 1–6)

| Day | Morning (Theory) | Afternoon (Code) | Evening (DSA) | Q&A |
|-----|------------------|------------------|---------------|-----|
| 1 | OSI Model, TCP/IP, HTTP/2 | Explore `placement/00-core-cs/` | Two Sum (Arrays) | 2 Q&A |
| 2 | DNS, CDN, Load Balancing | `practice/.gitkeep` → `practice/networks-basics.py` | Valid Parentheses (Stacks) | 2 Q&A |
| 3 | Processes & Threads, Scheduling | Write process vs thread comparison | Merge Sorted Array (Two Pointers) | 2 Q&A |
| 4 | Memory Management, Paging | `practice/os-concepts.py` | Best Time to Buy Stock (Sliding Window) | 2 Q&A |
| 5 | File Systems, Storage | Practice OS concepts code | Contains Duplicate (Hash Map) | 2 Q&A |
| 6 | Database Internals, B-Trees | Write B-tree visualization script | Review all 5 problems | 4 Q&A |

### Week 2: Python Basics (Days 7–13)

| Day | Morning (Theory) | Afternoon (Code) | Evening (DSA) | Q&A |
|-----|------------------|------------------|---------------|-----|
| 7 | Python Basics: vars, types, operators | `01-python/practice/basics.py` — variables | Palindrome Number (Math) | 2 Q&A |
| 8 | Control Flow: if/else, loops | `basics.py` — conditionals + loops | Fibonacci (DP) | 2 Q&A |
| 9 | Strings & Formatting | `basics.py` — string methods, f-strings | Valid Anagram (Strings) | 2 Q&A |
| 10 | Collections: lists, tuples, sets | `basics.py` — all collection types | Two Sum II (Two Pointers) | 2 Q&A |
| 11 | Dictionaries & Hash Maps | `basics.py` — dict operations | Group Anagrams (Hashing) | 2 Q&A |
| 12 | Functions, Scope, Lambdas | `basics.py` — function patterns | Reverse String (Two Pointers) | 2 Q&A |
| 13 | Modules & Packages | `basics.py` — import patterns | Review week 2 problems | 4 Q&A |

### Week 3: Python Intermediate (Days 14–20)

| Day | Morning (Theory) | Afternoon (Code) | Evening (DSA) | Q&A |
|-----|------------------|------------------|---------------|-----|
| 14 | File I/O & Exceptions | `basics.py` — file read/write, try/except | Move Zeroes (Two Pointers) | 2 Q&A |
| 15 | OOP: Classes, Inheritance | `basics.py` — class design | Linked List Cycle (Fast/Slow) | 2 Q&A |
| 16 | OOP: Magic Methods, Properties | `basics.py` — __str__, @property | Reverse Linked List (Linked List) | 2 Q&A |
| 17 | Decorators & Closures | `basics.py` — @decorator patterns | Middle of Linked List (Fast/Slow) | 2 Q&A |
| 18 | Generators & Iterators | `basics.py` — yield, generator exp | Merge Two Sorted Lists (Linked List) | 2 Q&A |
| 19 | Concurrency: threading, asyncio | `basics.py` — async/await basics | Remove Nth Node (Linked List) | 2 Q&A |
| 20 | Concurrency: multiprocessing | `basics.py` — Process, Pool | Review week 3 problems | 4 Q&A |

### Week 4: NumPy + Pandas (Days 21–27)

| Day | Morning (Theory) | Afternoon (Code) | Evening (DSA) | Q&A |
|-----|------------------|------------------|---------------|-----|
| 21 | NumPy: arrays, broadcasting | `01-python/practice/ml-from-scratch.py` — NumPy | Maximum Subarray (Kadane's) | 2 Q&A |
| 22 | NumPy: linear algebra ops | `ml-from-scratch.py` — matrix ops | Product Except Self (Arrays) | 2 Q&A |
| 23 | Pandas: Series, DataFrame | `ml-from-scratch.py` — DataFrame basics | Missing Number (Bit Manip) | 2 Q&A |
| 24 | Pandas: groupby, merge, pivot | `ml-from-scratch.py` — data wrangling | Find All Duplicates (Arrays) | 2 Q&A |
| 25 | Pandas Advanced: apply, pipe | `ml-from-scratch.py` — advanced ops | Subarray Sum Equals K (Prefix Sum) | 2 Q&A |
| 26 | Data Visualization: matplotlib, seaborn | `ml-from-scratch.py` — plots | Container Most Water (Two Pointers) | 2 Q&A |
| 27 | **Review Week 1-4** | Run `ml-from-scratch.py` end-to-end | Review all problems | 6 Q&A |

### Week 5: SQL (Days 28–34)

| Day | Morning (Theory) | Afternoon (Code) | Evening (DSA) | Q&A |
|-----|------------------|------------------|---------------|-----|
| 28 | SQL Basics: SELECT, WHERE, ORDER BY | Write queries in `02-sql/practice/` | Sort Colors (Dutch Flag) | 2 Q&A |
| 29 | Aggregate Functions: COUNT, SUM, AVG | Aggregation queries | First Bad Version (Binary Search) | 2 Q&A |
| 30 | JOINs: INNER, LEFT, RIGHT, FULL | Multi-table queries | Search Insert Position (BS) | 2 Q&A |

### Week 6: SQL Advanced (Days 31–37)

| Day | Morning (Theory) | Afternoon (Code) | Evening (DSA) | Q&A |
|-----|------------------|------------------|---------------|-----|
| 31 | Subqueries & CTEs | Subquery practice | Find Peak Element (BS) | 2 Q&A |
| 32 | Window Functions: ROW_NUMBER, RANK | Window function queries | Koko Eating Bananas (BS) | 2 Q&A |
| 33 | Set Operations: UNION, INTERSECT | Set query practice | Min in Rotated Array (BS) | 2 Q&A |
| 34 | Indexes & Performance Tuning | Create indexes, EXPLAIN ANALYZE | Search in Rotated Array (BS) | 2 Q&A |
| 35 | Database Design: Normalization | Design an e-commerce schema | Implement Trie (Trie) | 2 Q&A |
| 36 | Transactions & ACID Properties | BEGIN/COMMIT/ROLLBACK practice | Design Add/Search Words (Trie) | 2 Q&A |
| 37 | PostgreSQL Advanced: JSON, Full-Text | Advanced Postgres queries | Review week 5-6 problems | 4 Q&A |

### Week 7: Linux + Git (Days 38–44)

| Day | Morning (Theory) | Afternoon (Code) | Evening (DSA) | Q&A |
|-----|------------------|------------------|---------------|-----|
| 38 | Git Basics: init, add, commit, log | `04-git-linux/practice/git-commands.sh` | Max Depth Binary Tree (Trees) | 2 Q&A |
| 39 | Git Branching: branch, merge, rebase | Branch practice | Invert Binary Tree (Trees) | 2 Q&A |
| 40 | Git Workflow: PR, conflict resolution | Resolve merge conflicts | Same Tree (Trees) | 2 Q&A |
| 41 | Linux Commands: grep, find, awk, sed | `practice/linux-commands.sh` | Diameter of Binary Tree (Trees) | 2 Q&A |
| 42 | Bash Scripting: variables, loops, functions | `practice/bash-script.sh` | Balanced Binary Tree (Trees) | 2 Q&A |
| 43 | Networking: curl, netstat, ssh | `practice/networking.sh` | Subtree of Another Tree (Trees) | 2 Q&A |
| 44 | **Phase 1 Review** | Run all week 1-7 practice files | Review all DSA problems | 6 Q&A |

### Week 8: DSA — Arrays & Strings (Days 45–51)

| Day | Morning (Theory) | Afternoon (Code) | Evening (DSA) | Q&A |
|-----|------------------|------------------|---------------|-----|
| 45 | Time & Space Complexity | `03-dsa/practice/patterns.py` — complexity | 3Sum (Two Pointers) | 2 Q&A |
| 46 | Arrays: reverse, rotate, sliding window | `patterns.py` — array algorithms | Subarray Sums Div by K (Prefix) | 2 Q&A |
| 47 | Strings: palindrome, anagram, pattern | `patterns.py` — string algorithms | Longest Substring (Sliding Window) | 2 Q&A |
| 48 | Sliding Window: fixed + variable | `patterns.py` — window patterns | Min Window Substring (Sliding) | 2 Q&A |
| 49 | Two Pointers | `patterns.py` — two pointers | Trapping Rain Water (Two Pointers) | 2 Q&A |
| 50 | Hash Maps & Sets | `patterns.py` — hashing patterns | Longest Consecutive Sequence (Hashing) | 2 Q&A |
| 51 | **DSA Review** | Refactor `patterns.py` | Review all week 8 problems | 4 Q&A |

### Week 9: DSA — Linked Lists & Stacks (Days 52–58)

| Day | Morning (Theory) | Afternoon (Code) | Evening (DSA) | Q&A |
|-----|------------------|------------------|---------------|-----|
| 52 | Linked Lists: singly, doubly | `patterns.py` — LL operations | Add Two Numbers (Linked List) | 2 Q&A |
| 53 | Linked Lists: fast/slow pointer | `patterns.py` — cycle detection | Copy List Random Pointer (LL) | 2 Q&A |
| 54 | Stacks & Queues | `patterns.py` — stack/queue | Min Stack (Stack) | 2 Q&A |
| 55 | Monotonic Stack | `patterns.py` — monotonic | Daily Temperatures (Monotonic) | 2 Q&A |
| 56 | Queues: priority queue, deque | `patterns.py` — queue patterns | Sliding Window Max (Deque) | 2 Q&A |
| 57 | **DSA Review** | Time all solutions | Largest Rectangle in Histogram | 2 Q&A |
| 58 | **Phase 1 Wrap** | Write summary of all DSA patterns | Review 10 random problems | 4 Q&A |

### Week 10: DSA — Trees & Graphs (Days 59–65)

| Day | Morning (Theory) | Afternoon (Code) | Evening (DSA) | Q&A |
|-----|------------------|------------------|---------------|-----|
| 59 | Binary Trees: traversal (in/pre/post) | `patterns.py` — tree traversals | Binary Tree Inorder (DFS) | 2 Q&A |
| 60 | BST: insert, delete, validate | `patterns.py` — BST ops | Validate BST (Trees) | 2 Q&A |
| 61 | Heaps: min, max, K-th element | `patterns.py` — heap patterns | Kth Largest Element (Heap) | 2 Q&A |
| 62 | Tries: insert, search, prefix | `patterns.py` — trie | Word Search II (Trie + DFS) | 2 Q&A |
| 63 | Graphs: BFS, DFS | `patterns.py` — graph traversal | Number of Islands (BFS/DFS) | 2 Q&A |
| 64 | Graphs: shortest path, topological | `patterns.py` — Dijkstra, Kahn | Course Schedule (Topological) | 2 Q&A |
| 65 | **DSA Review** | Graph problem marathon | Clone Graph, Pacific Atlantic | 4 Q&A |

### Week 11: DSA — DP & Backtracking (Days 66–72)

| Day | Morning (Theory) | Afternoon (Code) | Evening (DSA) | Q&A |
|-----|------------------|------------------|---------------|-----|
| 66 | DP 1D: Fibonacci, climbing stairs | `patterns.py` — 1D DP | Climbing Stairs (DP) | 2 Q&A |
| 67 | DP: house robber, coin change | `patterns.py` — decision DP | Coin Change (DP) | 2 Q&A |
| 68 | DP 2D: LCS, edit distance | `patterns.py` — 2D DP | Longest Common Subsequence (DP) | 2 Q&A |
| 69 | DP: knapSack, partition | `patterns.py` — knapSack | Partition Equal Subset Sum (DP) | 2 Q&A |
| 70 | Backtracking: permutations, subsets | `patterns.py` — backtracking | Permutations (Backtracking) | 2 Q&A |
| 71 | Backtracking: N-Queens, sudoku | `patterns.py` — constraint solving | N-Queens (Backtracking) | 2 Q&A |
| 72 | **DSA Review + Phase 1 End** | All DSA patterns mastered | 10 problem sprint | 4 Q&A |

---

# PHASE 2: BACKEND ENGINEERING (Days 73–120)

---

### Week 12: FastAPI Basics (Days 73–79)

| Day | Morning (Theory) | Afternoon (Code) | Evening (DSA) | Q&A |
|-----|------------------|------------------|---------------|-----|
| 73 | REST API Fundamentals | `05-fastapi/practice/crud-api.py` — setup | Design HashMap (Design) | 2 Q&A |
| 74 | FastAPI Basics: routes, methods | `crud-api.py` — GET, POST routes | Min Remove Valid Parens (Stack) | 2 Q&A |
| 75 | Pydantic & Validation | `crud-api.py` — models, validators | Generate Parentheses (Backtracking) | 2 Q&A |
| 76 | Dependency Injection | `crud-api.py` — dependencies | Evaluate Reverse Polish (Stack) | 2 Q&A |
| 77 | Authentication & Authorization | `crud-api.py` — JWT, OAuth | LRU Cache (Design) | 2 Q&A |
| 78 | Database with SQLAlchemy | `crud-api.py` — ORM models | Task Scheduler (Greedy) | 2 Q&A |
| 79 | **Review + Q&A sprint** | API runs end-to-end | Design Twitter (OO Design) | 4 Q&A |

### Week 13: FastAPI Advanced (Days 80–86)

| Day | Morning (Theory) | Afternoon (Code) | Evening (DSA) | Q&A |
|-----|------------------|------------------|---------------|-----|
| 80 | Async Patterns in FastAPI | `crud-api.py` — async endpoints | K Closest Points (Heap) | 2 Q&A |
| 81 | Testing FastAPI with pytest | `tests/` — unit + integration | Top K Frequent (Heap) | 2 Q&A |
| 82 | Error Handling & Logging | `crud-api.py` — structured logging | Find Median Data Stream (Heap) | 2 Q&A |
| 83 | API Deployment | `Dockerfile` — containerize | Meeting Rooms II (Interval) | 2 Q&A |
| 84 | **Mini Project**: Build a Todo API | Todo API from scratch | Non-Overlapping Intervals (Greedy) | 2 Q&A |
| 85 | Code Review + Refactor | `crud-api.py` — production refactor | Insert Interval (Interval) | 2 Q&A |
| 86 | **Review + Q&A** | API deployed locally | Review all problems | 4 Q&A |

### Week 14: Docker & K8s (Days 87–93)

| Day | Morning (Theory) | Afternoon (Code) | Evening (DSA) | Q&A |
|-----|------------------|------------------|---------------|-----|
| 87 | Docker Basics: images, containers | `06-docker-k8s/practice/Dockerfile` | Rotate Image (Matrix) | 2 Q&A |
| 88 | Docker Compose: multi-service | `docker-compose.yml` | Spiral Matrix (Matrix) | 2 Q&A |
| 89 | Docker Best Practices | Multi-stage build | Set Matrix Zeroes (Matrix) | 2 Q&A |
| 90 | K8s Basics: pods, deployments | `practice/k8s-deployment.yaml` | Word Search (Matrix DFS) | 2 Q&A |
| 91 | K8s Config: ConfigMap, Secrets | `practice/k8s-config.yaml` | Number of Islands II (Union Find) | 2 Q&A |
| 92 | K8s Scaling: HPA, services | `practice/k8s-hpa.yaml` | Pacific Atlantic Flow (Matrix) | 2 Q&A |
| 93 | **Review + Deploy** | Dockerize the Todo API | Review matrix problems | 4 Q&A |

### Week 15: Cloud + System Design (Days 94–100)

| Day | Morning (Theory) | Afternoon (Code) | Evening (DSA) | Q&A |
|-----|------------------|------------------|---------------|-----|
| 94 | AWS Fundamentals: EC2, S3, RDS | `06-docker-k8s/practice/aws-cli.sh` | Design HashSet (Design) | 2 Q&A |
| 95 | AWS Containers: ECS, ECR | `practice/ecs-task.json` | Design Circular Queue (Design) | 2 Q&A |
| 96 | Azure & GCP Basics | Compare cloud providers | Serialize BST (Design) | 2 Q&A |
| 97 | CI/CD Pipelines: GitHub Actions | `practice/github-actions.yml` | Design Browser History (Design) | 2 Q&A |
| 98 | **Mini Project**: Deploy Todo API to cloud | Full CI/CD + deploy | Design Max Stack (Design) | 2 Q&A |
| 99 | Scalability Fundamentals | `07-system-design/practice/url-shortener.py` | Design Tic-Tac-Toe (Design) | 2 Q&A |
| 100 | Microservices Architecture | `url-shortener.py` — design doc | Design Snake Game (Design) | 4 Q&A |

### Week 16: System Design Deep Dive (Days 101–107)

| Day | Morning (Theory) | Afternoon (Code) | Evening (DSA) | Q&A |
|-----|------------------|------------------|---------------|-----|
| 101 | Message Queues: Kafka, RabbitMQ | `practice/queue-design.py` | Design Autocomplete System | 2 Q&A |
| 102 | Caching Strategies: Redis, CDN | `practice/cache-design.py` | Design File System | 2 Q&A |
| 103 | Database Scaling: replication, sharding | `practice/db-scaling.py` | Design In-Memory DB | 2 Q&A |
| 104 | CAP Theorem & Consistency Models | `practice/cap-sim.py` | Design Underground System | 2 Q&A |
| 105 | API Design Patterns | `practice/api-design.py` | Design ATM | 2 Q&A |
| 106 | Rate Limiting & Idempotency | `practice/rate-limiter.py` | Design Vending Machine | 2 Q&A |
| 107 | Monitoring & Observability | `practice/monitoring.py` | Review all OOD problems | 4 Q&A |

### Week 17: System Design Cases (Days 108–114)

| Day | Morning (Theory) | Afternoon (Code) | Evening (DSA) | Q&A |
|-----|------------------|------------------|---------------|-----|
| 108 | Design URL Shortener | `practice/url-shortener-solution.py` | TinyURL design (full) | 2 Q&A |
| 109 | Design ChatGPT | `practice/chatgpt-design.py` | ChatGPT architecture | 2 Q&A |
| 110 | Design WhatsApp | `practice/whatsapp-design.py` | WhatsApp architecture | 2 Q&A |
| 111 | Design Netflix | `practice/netflix-design.py` | Netflix architecture | 2 Q&A |
| 112 | Design Uber | `practice/uber-design.py` | Uber architecture | 2 Q&A |
| 113 | **Review all designs** | Compare tradeoffs | Mock system design interview | 4 Q&A |
| 114 | **Phase 2 Review** | Refactor all code | Full design round | 6 Q&A |

---

# PHASE 3: ML & DEEP LEARNING (Days 115–174)

---

### Week 18: ML Fundamentals (Days 115–121)

| Day | Morning (Theory) | Afternoon (Code) | Evening (DSA) | Q&A |
|-----|------------------|------------------|---------------|-----|
| 115 | ML Fundamentals, Types of ML | `08-ml/practice/linear-regression.py` — data prep | DSA review: Arrays | 2 Q&A |
| 116 | Linear Regression: math + code | `linear-regression.py` — OLS + SGD | DSA review: Strings | 2 Q&A |
| 117 | Gradient Descent variants | `linear-regression.py` — batch, mini-batch | DSA review: Two Pointers | 2 Q&A |
| 118 | Polynomial & Ridge Regression | `linear-regression.py` — regularization | DSA review: Sliding Window | 2 Q&A |
| 119 | Logistic Regression | `linear-regression.py` — sigmoid, binary | DSA review: Stacks | 2 Q&A |
| 120 | Logistic Regression: multi-class | `linear-regression.py` — softmax | DSA review: Queues | 2 Q&A |
| 121 | **Review + Metrics** | MSE, MAE, R², accuracy, precision | DSA review: Trees | 4 Q&A |

### Week 19: ML Algorithms (Days 122–128)

| Day | Morning (Theory) | Afternoon (Code) | Evening (DSA) | Q&A |
|-----|------------------|------------------|---------------|-----|
| 122 | Decision Trees: ID3, C4.5 | `08-ml/practice/linear-regression.py` — tree | DSA review: Heaps | 2 Q&A |
| 123 | Random Forest | `linear-regression.py` — ensemble | DSA review: Graphs BFS | 2 Q&A |
| 124 | SVM: hard margin, soft margin | `linear-regression.py` — SVM scratch | DSA review: Graphs DFS | 2 Q&A |
| 125 | Kernel Trick: RBF, polynomial | `linear-regression.py` — kernels | DSA review: Topological | 2 Q&A |
| 126 | Ensemble: Bagging vs Boosting | `linear-regression.py` — AdaBoost | DSA review: DP 1D | 2 Q&A |
| 127 | XGBoost, LightGBM | `linear-regression.py` — gradient boosting | DSA review: DP 2D | 2 Q&A |
| 128 | **Review ML Algorithms** | Compare all models on one dataset | DSA review: Backtracking | 4 Q&A |

### Week 20: Unsupervised + Eval (Days 129–135)

| Day | Morning (Theory) | Afternoon (Code) | Evening (DSA) | Q&A |
|-----|------------------|------------------|---------------|-----|
| 129 | K-Means Clustering | `linear-regression.py` — K-means | Random DSA: Medium (Arrays) | 2 Q&A |
| 130 | DBSCAN, Hierarchical | `linear-regression.py` — DBSCAN | Random DSA: Medium (Strings) | 2 Q&A |
| 131 | PCA: math + implementation | `linear-regression.py` — PCA from scratch | Random DSA: Medium (Trees) | 2 Q&A |
| 132 | t-SNE, UMAP | `linear-regression.py` — t-SNE vis | Random DSA: Medium (Graphs) | 2 Q&A |
| 133 | Model Evaluation: cross-val, ROC | `linear-regression.py` — k-fold, AUC | Random DSA: Medium (DP) | 2 Q&A |
| 134 | Hyperparameter Tuning: grid, random | `linear-regression.py` — GridSearchCV | Random DSA: Hard (1 problem) | 2 Q&A |
| 135 | **ML Review + Q&A** | Train a complete ML pipeline | 10 Q&A sprint | 6 Q&A |

### Week 21: Deep Learning Basics (Days 136–142)

| Day | Morning (Theory) | Afternoon (Code) | Evening (DSA) | Q&A |
|-----|------------------|------------------|---------------|-----|
| 136 | Neural Networks: perceptron, MLP | `09-dl/practice/mlp.py` — from scratch | DSA: Serialize BT (Design) | 3 Q&A |
| 137 | Forward Pass, Backpropagation | `mlp.py` — backprop math | DSA: Randomized Set (Design) | 3 Q&A |
| 138 | PyTorch: Tensors, Autograd | `mlp.py` — PyTorch tensor ops | DSA: Encode/Decode Strings | 3 Q&A |
| 139 | PyTorch: nn.Module, optim | `mlp.py` — PyTorch MLP | DSA: Design Log Storage | 3 Q&A |
| 140 | Training Loop, Loss Functions | `mlp.py` — train on synthetic data | DSA: Design Hit Counter | 3 Q&A |
| 141 | Regularization: dropout, batch norm | `mlp.py` — add dropout | DSA: Design Phone Directory | 3 Q&A |
| 142 | **Review + Debug** | Fix training, improve accuracy | Review all design DSAs | 4 Q&A |

### Week 22: CNN (Days 143–149)

| Day | Morning (Theory) | Afternoon (Code) | Evening (DSA) | Q&A |
|-----|------------------|------------------|---------------|-----|
| 143 | CNN: conv, pooling, padding | `09-dl/practice/cnn.py` — from scratch | DSA: Reorganize String (Greedy) | 3 Q&A |
| 144 | CNN Architecture: LeNet, AlexNet | `cnn.py` — PyTorch CNN | DSA: Task Scheduler (Greedy) | 3 Q&A |
| 145 | Advanced CNN: VGG, ResNet | `cnn.py` — ResNet block | DSA: Partition Labels (Greedy) | 3 Q&A |
| 146 | Transfer Learning | `cnn.py` — finetune pretrained | DSA: Jump Game II (Greedy) | 3 Q&A |
| 147 | Object Detection: YOLO, SSD | `cnn.py` — YOLO overview | DSA: Gas Station (Greedy) | 3 Q&A |
| 148 | Image Segmentation: U-Net | `cnn.py` — segmentation basics | DSA: Candy (Greedy) | 3 Q&A |
| 149 | **CNN Review** | Train on CIFAR-10 | Review all greedy problems | 4 Q&A |

### Week 23: RNN + Training (Days 150–156)

| Day | Morning (Theory) | Afternoon (Code) | Evening (DSA) | Q&A |
|-----|------------------|------------------|---------------|-----|
| 150 | RNN: sequence modeling | `09-dl/practice/rnn.py` — from scratch | DSA: Pow(x,n) (Binary Exp) | 3 Q&A |
| 151 | LSTM: gates, memory cell | `rnn.py` — LSTM from scratch | DSA: Single Number (Bit) | 3 Q&A |
| 152 | GRU, Bidirectional RNN | `rnn.py` — GRU + BiRNN | DSA: Sum of Subsets (Bit) | 3 Q&A |
| 153 | Training Pipelines: datasets, loaders | `rnn.py` — DataLoader, batching | DSA: Counting Bits (Bit) | 3 Q&A |
| 154 | Model Deployment: TorchScript | `rnn.py` — export model | DSA: Reverse Bits (Bit) | 3 Q&A |
| 155 | Deployment Best Practices | `rnn.py` — ONNX export | DSA: Bitwise AND Range (Bit) | 3 Q&A |
| 156 | **DL Review + Q&A** | Deploy model with FastAPI | Review all bit problems | 4 Q&A |

### Week 24: NLP + Transformers (Days 157–163)

| Day | Morning (Theory) | Afternoon (Code) | Evening (DSA) | Q&A |
|-----|------------------|------------------|---------------|-----|
| 157 | Text Preprocessing | `10-nlp/practice/tokenization.py` — BPE | DSA: Kth Largest (QuickSelect) | 3 Q&A |
| 158 | Word Embeddings: Word2Vec, GloVe | `tokenization.py` — embeddings | DSA: Sort List (Merge Sort) | 3 Q&A |
| 159 | Sequence Models: BERT, GPT | `tokenization.py` — HF pipeline | DSA: Largest Number (Sorting) | 3 Q&A |
| 160 | Attention Mechanism | `tokenization.py` — attention viz | DSA: Count Inversions (Sorting) | 3 Q&A |
| 161 | Transformer Architecture | `tokenization.py` — transformer block | DSA: Median Two Arrays (Binary) | 3 Q&A |
| 162 | BERT Fine-Tuning | `tokenization.py` — finetune BERT | DSA: All O(1) Data Structure | 3 Q&A |
| 163 | **NLP Review** | Build text classifier | Review all hard problems | 4 Q&A |

### Week 25: NLP Applications (Days 164–170)

| Day | Morning (Theory) | Afternoon (Code) | Evening (DSA) | Q&A |
|-----|------------------|------------------|---------------|-----|
| 164 | Hugging Face Ecosystem | `10-nlp/practice/hf-pipeline.py` | Random Medium (Graphs) | 3 Q&A |
| 165 | NLP Applications: NER, QA, Summarization | `hf-pipeline.py` — pipeline tasks | Random Medium (DP) | 3 Q&A |
| 166 | **Capstone 1 Start**: House Price API | `08-ml/practice/linear-regression.py` → FastAPI | Random Medium (Trees) | 3 Q&A |
| 167 | Capstone: Model Training + API | Build prediction endpoint | Random Medium (Arrays) | 3 Q&A |
| 168 | Capstone: Docker + Deploy | Containerize + deploy | Random Medium (Strings) | 3 Q&A |
| 169 | **Capstone Complete** | Demo + README | Full mock interview | 6 Q&A |
| 170 | **Phase 3 Review** | Refactor, document | Review all weak areas | 6 Q&A |

---

# PHASE 4: GENAI (Days 171–240)

---

### Week 26: LLMs & Prompt Engineering (Days 171–177)

| Day | Morning (Theory) | Afternoon (Code) | Evening (DSA) | Q&A |
|-----|------------------|------------------|---------------|-----|
| 171 | Foundation Models Overview | `11-llms/practice/openai-chat.py` — setup | DSA: Randomized Set (Design) | 3 Q&A |
| 172 | LLM APIs: OpenAI, Claude | `openai-chat.py` — chat completions | DSA: LFU Cache (Design) | 3 Q&A |
| 173 | Zero-Shot & Few-Shot Prompting | `openai-chat.py` — prompt patterns | DSA: All O(1) (Design) | 3 Q&A |
| 174 | Chain of Thought | `openai-chat.py` — CoT examples | DSA: Time Map (Design) | 3 Q&A |
| 175 | Structured Output | `openai-chat.py` — JSON mode | DSA: Range Module (Design) | 3 Q&A |
| 176 | Context Management | `openai-chat.py` — windowing | DSA: My Calendar I (Design) | 3 Q&A |
| 177 | **Review + Cost Analysis** | Token tracking, caching | Review all design problems | 4 Q&A |

### Week 27: LLM Advanced (Days 178–184)

| Day | Morning (Theory) | Afternoon (Code) | Evening (DSA) | Q&A |
|-----|------------------|------------------|---------------|-----|
| 178 | LLM Evaluation | `11-llms/practice/openai-chat.py` — eval | DSA: Subtree Another (Trees) | 3 Q&A |
| 179 | Cost & Latency Optimization | `openai-chat.py` — caching, batching | DSA: Lowest Common Ancestor (Trees) | 3 Q&A |
| 180 | Prompt Injection Defense | `openai-chat.py` — sanitization | DSA: BT Right Side View (Trees) | 3 Q&A |
| 181 | **Mini Project**: Chatbot with memory | Conversation history | DSA: BT Zigzag Level (Trees) | 3 Q&A |
| 182 | Project: Add streaming | Streaming responses | DSA: Kth Smallest BST (Trees) | 3 Q&A |
| 183 | Project: Add system prompts | Prompt templates | DSA: BT Max Path Sum (Trees) | 3 Q&A |
| 184 | **Review + Deploy** | Deploy chatbot | Review all tree problems | 4 Q&A |

### Week 28: RAG (Days 185–191)

| Day | Morning (Theory) | Afternoon (Code) | Evening (DSA) | Q&A |
|-----|------------------|------------------|---------------|-----|
| 185 | RAG Introduction | `12-rag/practice/basic-rag.py` — document load | DSA: Word Break (DP) | 3 Q&A |
| 186 | Embedding Models | `basic-rag.py` — embeddings | DSA: Palindrome Partition (DP) | 3 Q&A |
| 187 | Vector Database: Chroma, Qdrant | `basic-rag.py` — vector store | DSA: Decode Ways (DP) | 3 Q&A |
| 188 | Chunking Strategies | `basic-rag.py` — chunkers | DSA: Unique Paths (DP) | 3 Q&A |
| 189 | Document Retrieval | `basic-rag.py` — similarity search | DSA: Jump Game (DP) | 3 Q&A |
| 190 | RAG Pipeline Design | `basic-rag.py` — full pipeline | DSA: Longest Palindromic Substring (DP) | 3 Q&A |
| 191 | **Review RAG** | Test on 10 documents | Review all DP problems | 4 Q&A |

### Week 29: RAG Advanced (Days 192–198)

| Day | Morning (Theory) | Afternoon (Code) | Evening (DSA) | Q&A |
|-----|------------------|------------------|---------------|-----|
| 192 | Advanced RAG: HyDE, RAG-Fusion | `basic-rag.py` — HyDE implementation | DSA: Asteroid Collision (Stack) | 3 Q&A |
| 193 | RAG Evaluation: RAGAS | `basic-rag.py` — eval metrics | DSA: Car Fleet (Stack) | 3 Q&A |
| 194 | Production RAG: caching, monitoring | `basic-rag.py` — production setup | DSA: Sum Subarray Mins (Stack) | 3 Q&A |
| 195 | Hybrid Search + Reranking | `basic-rag.py` — hybrid search | DSA: Remove K Digits (Stack) | 3 Q&A |
| 196 | **Mini Project**: RAG Chatbot | Build with Streamlit UI | DSA: Stock Span (Stack) | 3 Q&A |
| 197 | Project: Add citations | Source attribution | DSA: Valid Stack Sequences (Stack) | 3 Q&A |
| 198 | **Review + Q&A** | RAG system complete | Review all stack problems | 4 Q&A |

### Week 30: AI Agents (Days 199–205)

| Day | Morning (Theory) | Afternoon (Code) | Evening (DSA) | Q&A |
|-----|------------------|------------------|---------------|-----|
| 199 | AI Agents Foundations | `13-agents/practice/react-agent.py` — setup | DSA: Alien Dictionary (Graph) | 3 Q&A |
| 200 | Agent Architectures: ReAct, Plan-and-Execute | `react-agent.py` — ReAct loop | DSA: Cheapest Flights (Graph) | 3 Q&A |
| 201 | LangGraph Basics: nodes, edges | `react-agent.py` — LangGraph graph | DSA: Network Delay (Graph) | 3 Q&A |
| 202 | Tool Use & Function Calling | `react-agent.py` — tool registry | DSA: Min Height Trees (Graph) | 3 Q&A |
| 203 | Memory & State | `react-agent.py` — conversation memory | DSA: Reconstruct Itinerary (Graph) | 3 Q&A |
| 204 | Multi-Agent Systems | `react-agent.py` — supervisor agent | DSA: Graph Valid Tree (Graph) | 3 Q&A |
| 205 | **Review Agents** | Test agent on real tasks | Review all graph problems | 4 Q&A |

### Week 31: LangGraph (Days 206–212)

| Day | Morning (Theory) | Afternoon (Code) | Evening (DSA) | Q&A |
|-----|------------------|------------------|---------------|-----|
| 206 | LangGraph Advanced: branching, loops | `13-agents/practice/langgraph-advanced.py` | DSA: Longest Inc Path (Matrix) | 3 Q&A |
| 207 | Human-in-the-Loop | `langgraph-advanced.py` — approval | DSA: Max Rectangle (Matrix) | 3 Q&A |
| 208 | Agent Observability | `langgraph-advanced.py` — tracing | DSA: Maximal Square (Matrix) | 3 Q&A |
| 209 | Production Agents: error handling, retry | `langgraph-advanced.py` — production | DSA: Dungeon Game (Matrix) | 3 Q&A |
| 210 | Advanced Agent Patterns | `langgraph-advanced.py` — reflection | DSA: Surrounded Regions (Matrix) | 3 Q&A |
| 211 | **Mini Project**: Research Agent | Web research with tools | DSA: Minimum Path Sum (Matrix) | 3 Q&A |
| 212 | **Review + Q&A** | Agent system complete | Review all matrix problems | 4 Q&A |

### Week 32: Fine-Tuning (Days 213–219)

| Day | Morning (Theory) | Afternoon (Code) | Evening (DSA) | Q&A |
|-----|------------------|------------------|---------------|-----|
| 213 | When to Fine-Tune vs Prompt | `14-fine-tuning/practice/lora-finetune.py` | DSA: Longest Consec Seq (Hashing) | 3 Q&A |
| 214 | Full Fine-Tuning Theory | `lora-finetune.py` — full FT setup | DSA: 4Sum (Two Pointers) | 3 Q&A |
| 215 | LoRA Theory + Math | `lora-finetune.py` — LoRA layers | DSA: Subarrays K Distinct (Sliding) | 3 Q&A |
| 216 | LoRA Implementation | `lora-finetune.py` — train LoRA | DSA: Min Window Substring (Sliding) | 3 Q&A |
| 217 | QLoRA & Quantization | `lora-finetune.py` — QLoRA config | DSA: Find Anagrams (Sliding) | 3 Q&A |
| 218 | Instruction Tuning | `lora-finetune.py` — dataset format | DSA: Permutation String (Sliding) | 3 Q&A |
| 219 | **Review + Evaluate** | Compare base vs finetuned | Review all sliding window | 4 Q&A |

### Week 33: Fine-Tuning Advanced (Days 220–226)

| Day | Morning (Theory) | Afternoon (Code) | Evening (DSA) | Q&A |
|-----|------------------|------------------|---------------|-----|
| 220 | DPO & Preference Tuning | `14-fine-tuning/practice/dpo.py` | DSA: Max Width BT (BFS) | 3 Q&A |
| 221 | Evaluating Fine-Tuned Models | `dpo.py` — eval benchmarks | DSA: Level Order (BFS) | 3 Q&A |
| 222 | **Capstone 2 Start**: Resume ATS Analyzer | Project scaffold | DSA: Right Side View (BFS) | 3 Q&A |
| 223 | Capstone: RAG + LLM pipeline | Resume parsing + analysis | DSA: Avg Levels BT (BFS) | 3 Q&A |
| 224 | Capstone: FastAPI + Deploy | Full API | DSA: Cousins BT (BFS) | 3 Q&A |
| 225 | **Capstone Complete** | Demo + deploy | Full mock ML interview | 6 Q&A |
| 226 | **Phase 4 Review** | All GenAI code refactored | 10 Q&A sprint | 6 Q&A |

---

# PHASE 5: PRODUCTION & SYSTEMS (Days 227–260)

---

### Week 34: AI Eval & Observability (Days 227–233)

| Day | Morning (Theory) | Afternoon (Code) | Evening (DSA) | Q&A |
|-----|------------------|------------------|---------------|-----|
| 227 | Evaluation Metrics | `15-eval/practice/llm-judge.py` — metrics | Random Medium (Strings) | 3 Q&A |
| 228 | LLM-as-Judge | `llm-judge.py` — judge prompt | Random Medium (Arrays) | 3 Q&A |
| 229 | Evaluation Datasets | `llm-judge.py` — dataset prep | Random Medium (DP) | 3 Q&A |
| 230 | Observability: LangFuse, W&B | `llm-judge.py` — tracing | Random Medium (Trees) | 3 Q&A |
| 231 | Tracing & Monitoring | `llm-judge.py` — custom traces | Random Medium (Graphs) | 3 Q&A |
| 232 | Alerting & Incident Response | `llm-judge.py` — alert rules | Random Hard (1 problem) | 3 Q&A |
| 233 | **Review + Dashboard** | Build eval dashboard | Review all weak DSA areas | 4 Q&A |

### Week 35: MLOps (Days 234–240)

| Day | Morning (Theory) | Afternoon (Code) | Evening (DSA) | Q&A |
|-----|------------------|------------------|---------------|-----|
| 234 | Experiment Tracking | `16-mlops/practice/mlflow-tracking.py` | Random Hard (DP) | 3 Q&A |
| 235 | Prompt Versioning | `mlflow-tracking.py` — prompt registry | Random Hard (Graphs) | 3 Q&A |
| 236 | Data Versioning: DVC | `mlflow-tracking.py` — DVC setup | Random Hard (Trees) | 3 Q&A |
| 237 | CI/CD for AI | `.github/workflows/` — ML pipeline | Random Hard (Arrays) | 3 Q&A |
| 238 | Model Serving: TorchServe, BentoML | `mlflow-tracking.py` — serving | Random Hard (Strings) | 3 Q&A |
| 239 | Drift Monitoring | `mlflow-tracking.py` — drift detection | Random Hard (Design) | 3 Q&A |
| 240 | **Review + Pipeline** | End-to-end MLOps pipeline | Full mock system design | 4 Q&A |

### Week 36: AI Security (Days 241–247)

| Day | Morning (Theory) | Afternoon (Code) | Evening (DSA) | Q&A |
|-----|------------------|------------------|---------------|-----|
| 241 | AI Threat Landscape | `17-security/practice/input-sanitizer.py` | DSA: Text Justification (String) | 3 Q&A |
| 242 | Prompt Injection Defense | `input-sanitizer.py` — injection detector | DSA: Valid Number (String) | 3 Q&A |
| 243 | Content Filtering | `input-sanitizer.py` — filter pipeline | DSA: Interleaving String (DP) | 3 Q&A |
| 244 | Guardrails Frameworks | `input-sanitizer.py` — Guardrails AI | DSA: Distinct Subseq (DP) | 3 Q&A |
| 245 | Secret & Key Management | `input-sanitizer.py` — vault integration | DSA: Edit Distance (DP) | 3 Q&A |
| 246 | Compliance & Ethics | `input-sanitizer.py` — audit log | DSA: Burst Balloons (DP) | 3 Q&A |
| 247 | **Review + Audit** | Security audit checklist | Review all hard DP | 4 Q&A |

### Week 37: Multimodal AI (Days 248–254)

| Day | Morning (Theory) | Afternoon (Code) | Evening (DSA) | Q&A |
|-----|------------------|------------------|---------------|-----|
| 248 | Computer Vision Basics | `18-multimodal/practice/image-classify.py` | Random Medium (Linked Lists) | 3 Q&A |
| 249 | Object Detection | `image-classify.py` — detect objects | Random Medium (Stacks) | 3 Q&A |
| 250 | Image Segmentation | `image-classify.py` — segment images | Random Medium (Queues) | 3 Q&A |
| 251 | OCR & Document AI | `image-classify.py` — OCR pipeline | Random Medium (Bit) | 3 Q&A |
| 252 | Speech-to-Text | `image-classify.py` — whisper | Random Medium (Math) | 3 Q&A |
| 253 | Voice Agents | `image-classify.py` — voice assistant | Random Medium (Intervals) | 3 Q&A |
| 254 | **Review + Demo** | Build multimodal demo | Full mock ML system design | 4 Q&A |

### Week 38: Adv Agents + Trending (Days 255–260)

| Day | Morning (Theory) | Afternoon (Code) | Evening (DSA) | Q&A |
|-----|------------------|------------------|---------------|-----|
| 255 | Advanced Agent: Context Engineering | `22-adv-agents/practice/agent-harness.py` | Random Hard (Trees) | 3 Q&A |
| 256 | MCP Protocol + Tools | `agent-harness.py` — MCP server | Random Hard (Graphs) | 3 Q&A |
| 257 | Frontier LLM APIs | `23-trending/practice/deepseek-r1.py` | Random Hard (DP) | 3 Q&A |
| 258 | Agent Platforms: OpenClaw, Dify | `agent-harness.py` — OpenClaw agent | Random Hard (Arrays) | 3 Q&A |
| 259 | Dev Toolkits: n8n, Vercel AI SDK | `deepseek-r1.py` — Vercel AI | Random Hard (Design) | 3 Q&A |
| 260 | Model Ecosystem: Ollama, vLLM | `deepseek-r1.py` — local models | Full mock system design | 6 Q&A |

---

# PHASE 6: CAPSTONES & INTERVIEW (Days 261–300)

---

### Week 39: Capstone 3 — Enterprise RAG (Days 261–267)

| Day | Morning (Theory) | Afternoon (Code) | Evening (DSA) | Q&A |
|-----|------------------|------------------|---------------|-----|
| 261 | Plan: RAG platform architecture | Scaffold project | 2 DSA: Medium (Arrays) | 3 Q&A |
| 262 | Build: Document ingestion pipeline | Loaders + chunkers + embed | 2 DSA: Medium (Strings) | 3 Q&A |
| 263 | Build: Vector store + retrieval | Qdrant + hybrid search | 2 DSA: Medium (Trees) | 3 Q&A |
| 264 | Build: LLM integration + streaming | GPT + streaming response | 2 DSA: Medium (Graphs) | 3 Q&A |
| 265 | Build: Web UI with Streamlit | Chat interface | 2 DSA: Medium (DP) | 3 Q&A |
| 266 | Deploy: Docker + cloud | Full deployment | 1 DSA: Hard (Random) | 6 Q&A |
| 267 | **Demo + Documentation** | README, screenshots, video | No DSA — deploy day | Review all |

### Week 40: Capstone 4 — Multi-Agent Support (Days 268–274)

| Day | Morning (Theory) | Afternoon (Code) | Evening (DSA) | Q&A |
|-----|------------------|------------------|---------------|-----|
| 268 | Plan: multi-agent architecture | LangGraph design doc | 2 DSA: Medium (Arrays) | 3 Q&A |
| 269 | Build: agent definitions + tools | Customer support agents | 2 DSA: Medium (Strings) | 3 Q&A |
| 270 | Build: supervisor agent | Routing + escalation | 2 DSA: Medium (Trees) | 3 Q&A |
| 271 | Build: human-in-the-loop | Approval workflows | 2 DSA: Medium (Graphs) | 3 Q&A |
| 272 | Build: monitoring dashboard | LangFuse tracing | 2 DSA: Medium (DP) | 3 Q&A |
| 273 | Deploy + Test | Load testing | 1 DSA: Hard (Random) | 6 Q&A |
| 274 | **Demo + Documentation** | Show multi-agent flow | No DSA — deploy day | Review all |

### Week 41: Capstone 5 — Full AI SaaS (Days 275–281)

| Day | Morning (Theory) | Afternoon (Code) | Evening (DSA) | Q&A |
|-----|------------------|------------------|---------------|-----|
| 275 | Plan: SaaS architecture | Auth, billing, API design | Mock interview: System Design | 3 Q&A |
| 276 | Build: FastAPI + auth + DB | User management | Mock interview: ML Design | 3 Q&A |
| 277 | Build: Core AI feature | Your unique value | Mock interview: DSA | 3 Q&A |
| 278 | Build: Frontend (Streamlit) | Dashboard + UI | Mock interview: LLM | 3 Q&A |
| 279 | Build: CI/CD + Docker | Full pipeline | Mock interview: Behavioral | 3 Q&A |
| 280 | Test + Deploy to cloud | Production deployment | Mock interview: Full round | 6 Q&A |
| 281 | **Launch + Demo** | Live URL + README | No DSA — launch day | Review all |

### Week 42: Portfolio (Days 282–288)

| Day | Morning (Theory) | Afternoon (Code) | Evening (DSA) | Q&A |
|-----|------------------|------------------|---------------|-----|
| 282 | GitHub Profile Optimization | Update profile, pin repos | DSA: 3 random Medium | 5 Q&A |
| 283 | Repository Structure | Clean up all repos | DSA: 3 random Medium | 5 Q&A |
| 284 | Technical Blogging | Write 1st blog post | DSA: 2 random Medium | 5 Q&A |
| 285 | LinkedIn Optimization | Update headline, about, projects | DSA: 2 random Medium | 5 Q&A |
| 286 | Open Source Contribution | Fix 1 issue in a project | DSA: 1 random Hard | 5 Q&A |
| 287 | Portfolio Website | Deploy portfolio | DSA: 1 random Hard | 5 Q&A |
| 288 | **Portfolio Review** | Full audit | Mock behavioral | 10 Q&A |

### Week 43: Interview Prep — DSA (Days 289–295)

| Day | Morning (Theory) | Afternoon (Code) | Evening (DSA) | Q&A |
|-----|------------------|------------------|---------------|-----|
| 289 | DSA Patterns Mastery | Review all 18 patterns | **30 min DSA sprint** | 10 Q&A |
| 290 | SQL Problem Bank | 10 SQL problems | **30 min DSA sprint** | 10 Q&A |
| 291 | Backend Coding Interview | 2 system design problems | **30 min DSA sprint** | 10 Q&A |
| 292 | ML Foundations Interview | Review all ML concepts | **30 min DSA sprint** | 10 Q&A |
| 293 | LLM & RAG Interview | Review GenAI concepts | **30 min DSA sprint** | 10 Q&A |
| 294 | AI Agents Interview | Review agent patterns | **30 min DSA sprint** | 10 Q&A |
| 295 | System Design Interview | 2 full design rounds | **30 min DSA sprint** | 10 Q&A |

### Week 44: Final Mock Interviews (Days 296–300)

| Day | Morning (Theory) | Afternoon (Code) | Evening (DSA) | Q&A |
|-----|------------------|------------------|---------------|-----|
| 296 | Behavioral STAR | 5 behavioral stories | Mock DSA (45 min) | 20 Q&A |
| 297 | Resume + Portfolio Review | Final polish | Mock System Design (60 min) | 20 Q&A |
| 298 | Salary Negotiation | Research benchmarks | Mock ML Design (45 min) | 20 Q&A |
| 299 | Full Mock Round 1 (Company A) | 4-hour mock | Full interview simulation | 30 Q&A |
| 300 | **Full Mock Round 2 (Company B)** | **4-hour mock** | **Full interview simulation** | **30 Q&A** |

---

## SUMMARY STATS

| Metric | Total |
|--------|-------|
| **Days** | 300 (42 weeks, ~10 months) |
| **Theory Hours** | 300 (1hr/day) |
| **Code Hours** | 600 (2hr/day) |
| **DSA Hours** | 300 (1hr/day) |
| **DSA Problems** | ~600 |
| **Interview Q&A** | 2,440+ |
| **Capstone Projects** | 5 |
| **Lines of Code** | 15,000+ |

## WEEKEND RULE

Take 1 day off per week. Use it for:
- Review weak concepts
- Update progress tracker
- Write a weekly review (`tracker/weekly-review.md`)
- Rest

## TOOLS

```powershell
# Track progress daily
Copy-Item tracker/daily-log-template.md journals/YYYY-MM-DD.md
# Fill it out during the day

# View stats
powershell -File tracker/stats.ps1

# Run learning dashboard
npx ts-node learning-methods/learning-dashboard.ts

# Spaced repetition
npx ts-node learning-methods/spaced-repetition.ts
```
