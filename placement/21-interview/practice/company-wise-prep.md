# Company-Wise Interview Preparation

## 1. Google

### Process

| Round | Type | Duration | Details |
|-------|------|----------|---------|
| Resume Screen | — | — | Recruiter reviews resume for CS fundamentals fit |
| Phone Screen | DSA | 45 min | One coding question on LeetCode Medium/Hard; shared Google Doc |
| Onsite Round 1 | DSA | 45 min | Algorithm & data structures (DP, Graphs heavy) |
| Onsite Round 2 | DSA | 45 min | Another coding round — expect harder variant of Phone screen |
| Onsite Round 3 | System Design | 45 min | Design a large-scale distributed system |
| Onsite Round 4 | Googleyness | 45 min | Behavioral + Leadership + Cultural fit |
| Hiring Committee | Review | — | All feedback bundled; HC decides hire/no-hire |
| Team Matching | — | varying | Only after passing HC; match with team based on skills |

**Total timeline**: 4–8 weeks from phone screen to offer

### Most Asked DSA Patterns

| Pattern | Frequency | Example Problems |
|---------|-----------|-----------------|
| Dynamic Programming | Very High | Longest Increasing Subsequence, Edit Distance, Coin Change 2, Burst Balloons |
| Graphs (DFS/BFS) | Very High | Number of Islands, Alien Dictionary, Word Ladder, Course Schedule II |
| Trees (BST, Tries) | High | Serialize & Deserialize BST, LCA of Binary Tree, Word Search II |
| Arrays & Strings | Medium | Next Permutation, Trapping Rain Water, Longest Substring Without Repeats |
| Intervals | Medium | Merge Intervals, Insert Interval, Meeting Rooms II |
| Recursion/Backtracking | High | N-Queens, Sudoku Solver, Generate Parentheses |
| Greedy | Medium | Jump Game II, Candy, Minimum Platforms |
| HashMaps & Heaps | Medium | Top K Frequent Elements, LRU Cache, Find Median from Data Stream |

**Must-Know**: Trie, Disjoint Set Union (Union-Find), Segment Tree, Fenwick Tree, Topological Sort

### System Design Focus Areas

| Topic | Importance | Examples Asked |
|-------|------------|---------------|
| Distributed Storage | Critical | Design Google Docs, Google Drive |
| Video Streaming | High | Design YouTube, Design Google Meet |
| Search | High | Design Google Search, Autocomplete |
| Messaging | High | Design Google Chat, Pub-Sub system |
| Rate Limiting | Medium | Design a rate limiter |
| Consistent Hashing | Medium | Design a distributed cache |
| CAP Theorem | Critical | Understand tradeoffs — always discuss |
| Scalability | Critical | Sharding, Replication, Load Balancing |
| Consensus | Medium | Paxos, Raft basics |

### ML/AI Questions Asked

| Topic | Frequency | Details |
|-------|-----------|---------|
| ML Fundamentals | Very High | Bias-variance tradeoff, overfitting, regularization (L1 vs L2) |
| Logistic Regression | High | Derivation, cost function, why cross-entropy |
| Decision Trees | Medium | Gini impurity, entropy, pruning |
| Neural Networks | High | Backpropagation, vanishing gradients, activation functions |
| Recommendation Systems | High | Collaborative filtering, content-based, matrix factorization |
| Ranking | High | PageRank, Learning to Rank (LTR) |
| NLP Basics | Medium | Word2Vec, GloVe, Transformers intuition |
| A/B Testing | High | Statistical significance, power analysis, peeking problem |

### Tips from Real Experiences

- Write **compilable, clean code** — no pseudo-code. They run mental compilation.
- Start with brute force, then **optimize aloud** — don't jump to optimal solution.
- Communicate constantly. Explain tradeoffs before writing code.
- For Googleyness: use **STAR (Situation, Task, Action, Result)** format. Show humility, curiosity, and leadership without authority.
- If stuck, ask clarifying questions. Google values **problem-solving process** more than the final answer.
- System design: start vague, then **iterate**. Don't try to design everything in the first 5 minutes.
- Practice writing code on paper / Google Docs — no IDE autocomplete.
- Use **progressive disclosure**: "First I'll handle the base case, then extend..."
- For design rounds, draw the architecture (boxes-and-arrows) and **explain each component**.

### Sample Questions

1. **DSA**: Given an array of integers, find the longest increasing subsequence. Optimize from O(n²) to O(n log n).
2. **DSA**: Clone a graph (undirected, connected) with possible cycles.
3. **DSA**: Find all words in a 2D board using a Trie (Word Search II).
4. **DSA**: Design a data structure that supports insert, delete, search, and getRandom in O(1).
5. **System Design**: Design a URL shortener (like bit.ly). Billions of URLs, high write throughput.
6. **System Design**: Design Google Docs with real-time collaboration (CRDTs vs OT).
7. **System Design**: Design YouTube — video upload, transcoding, streaming, recommendations.
8. **ML**: Explain how you'd design a spam filter for Gmail.
9. **ML**: How would you evaluate a search ranking algorithm offline?
10. **Googleyness**: Tell me about a time you disagreed with your manager. What did you do?

---

## 2. Microsoft

### Process

| Round | Type | Duration | Details |
|-------|------|----------|---------|
| Recruiter Screen | HR | 30 min | Background, motivation, logistics |
| Phone Screen | DSA + Design | 45 min | 1–2 coding problems + basic design discussion |
| Onsite (loop) | 4–5 rounds | 45 min each | Mix of DSA, System Design, Behavioral (STAR/Avoid-Champion) |
| F2F with Hiring Manager | Technical + Behavioral | 45 min | Deep dive into experience, design decisions |
| ASAPP (Microsoft-specific) | Behavioral | 45 min | "Avoid-Champion" questions — inclusive leadership |

**Total timeline**: 3–6 weeks

### Most Asked DSA Patterns

| Pattern | Frequency | Example Problems |
|---------|-----------|-----------------|
| Arrays & Strings | Very High | Rotate Array, Reverse Words in a String, String to Integer (atoi) |
| Trees (Binary Tree, BST) | Very High | Invert Binary Tree, Level Order Traversal, LCA, Max Path Sum |
| Linked Lists | High | Reverse a Linked List, Detect Cycle, Merge Two Sorted Lists |
| Matrix | High | Spiral Matrix, Rotate Image, Set Matrix Zeroes |
| Dynamic Programming | Medium | Longest Palindromic Substring, Decode Ways |
| Recursion | High | Generate Parentheses, Permutations, Power Set |
| Two Pointers | Medium | 3Sum, Container With Most Water, Remove Duplicates |
| HashMaps | Medium | Two Sum, Group Anagrams, First Missing Positive |
| Sorting & Searching | Medium | Find Peak Element, Search in Rotated Sorted Array |

**Must-Know**: Recursion (most Microsoft problems can be solved recursively), In-place manipulation, ASCII/character arrays

### System Design Focus Areas

| Topic | Importance | Examples Asked |
|-------|------------|---------------|
| Azure/Cloud Systems | Very High | Design a blob storage system (like Azure Blob) |
| Distributed Databases | High | Design a distributed key-value store |
| API Design | High | Design RESTful APIs for a service |
| Microservices | Very High | Decompose a monolith, service communication, failures |
| Messaging Queues | Medium | Design a message queue (like Azure Service Bus) |
| Caching | High | Design a distributed cache |
| Real-time Systems | Medium | Design a collaborative whiteboard |
| Data Pipelines | Medium | Design a data processing pipeline (ETL) |

### ML/AI Questions Asked

| Topic | Frequency | Details |
|-------|-----------|---------|
| ML Pipelines | High | Feature engineering, data preprocessing, model deployment |
| Azure ML / Custom Vision | Medium | How to use pre-built AI services |
| Deep Learning basics | Medium | CNN, RNN, Transformers — high level |
| NLP | Medium | Text classification, sentiment analysis pipelines |
| Reinforcement Learning | Low | Basic concepts (reward, policy) |
| MLOps | Medium | CI/CD for ML, model versioning, monitoring drift |
| Ethical AI | High | Bias in models, fairness, explainability (Responsible AI) |

### Tips from Real Experiences

- Microsoft values **collaboration** over raw genius. Show you can work with others.
- For behavioral, use **STAR** but also the **Avoid-Champion** framework: "What would you avoid?" + "What would you champion?"
- **Think aloud** but be concise. Microsoft interviewers appreciate clarity and structure.
- DSA questions tend to be more **practical** than theoretical — often tied to real-world problems.
- If asked about design, **consider Azure services**. Show cloud awareness.
- For System Design, expect more **API-centric** questions compared to Google.
- **Don't ignore edge cases** — especially null/invalid inputs, integer overflow, empty data.
- **Prepare for "Why Microsoft?"** — be specific about products (Azure, Teams, VS Code, Copilot).
- Practice **writing on a whiteboard** (or in your mind). Microsoft still does manyonsite whiteboard rounds.
- **Growth mindset** is a core value. When a mistake is pointed out, accept it gracefully.

### Sample Questions

1. **DSA**: Given a string, reverse the order of words. Handle multiple spaces.
2. **DSA**: Find the lowest common ancestor of two nodes in a binary tree.
3. **DSA**: Implement atoi (string to integer) with overflow handling.
4. **DSA**: Merge two sorted linked lists into one sorted list.
5. **System Design**: Design a cloud file storage service like OneDrive.
6. **System Design**: Design a URL shortener with telemetry (click tracking).
7 **System Design**: Design a real-time collaborative document editor (simplified).
8. **ML**: How would you build a text classification system to detect toxic comments?
9. **ML**: Describe a machine learning pipeline from data ingestion to deployment.
10. **Behavioral**: Tell me about a time you took initiative on a project. What was the outcome?

---

## 3. Amazon

### Process

| Round | Type | Duration | Details |
|-------|------|----------|---------|
| Recruiter Screen | HR | 30 min | Logistics, role discussion, LP overview |
| Online Assessment (OA) | DSA + Work Styles | 90 min | 2–3 coding problems + Logical reasoning + Work Styles assessment (LP-based) |
| Phone Screen (if SDE1/SDE2) | DSA | 60 min | 1–2 LeetCode Medium problems |
| Onsite Loop | 4–5 rounds | 45–60 min each | 2x DSA + 1 System Design + 2x Bar Raisers (LP-heavy) |
| Bar Raiser | Behavioral + Design | 60 min | Senior interviewer; ensures the bar is met. Deep LP questions. |

**Total timeline**: 3–8 weeks

**Key Differentiator**: Amazon's interview process is **Leadership Principles (LP) driven**. Every answer must map to an LP.

### Most Asked DSA Patterns

| Pattern | Frequency | Example Problems |
|---------|-----------|-----------------|
| Arrays | Very High | Two Sum, Product of Array Except Self, Subarray Sum Equals K |
| Strings | Very High | Longest Substring Without Repeating Characters, Group Anagrams |
| Trees | High | Level Order Traversal, Symmetric Tree, Binary Tree Zigzag |
| Dynamic Programming | Medium | Coin Change, Longest Common Subsequence, Maximum Subarray |
| Recursion/Backtracking | Medium | Letter Combinations of a Phone Number, Permutations |
| Heaps | Medium | Top K Frequent Words, Merge K Sorted Lists |
| Stacks & Queues | Medium | Valid Parentheses, Min Stack, Evaluate Reverse Polish Notation |
| Linked Lists | Medium | Add Two Numbers, Reverse Nodes in k-Group |
| Binary Search | Medium | Search in Rotated Sorted Array, Find Minimum in Rotated Array |
| Graphs | Low-Medium | Number of Islands, Clone Graph (less frequent than Google) |

**Must-Know**: HashMap-based optimizations, Sliding Window algorithms

### System Design Focus Areas

| Topic | Importance | Examples Asked |
|-------|------------|---------------|
| E-commerce Systems | Critical | Design Amazon.com, Design Shopping Cart, Design Checkout |
| Scalable Web Services | Very High | Design a rate limiter, Design a load balancer |
| Data Stores | High | Design DynamoDB-like key-value store, Design a distributed cache |
| Event-driven Architecture | High | Design a notification system, Design order processing pipeline |
| Real-time Inventory | Medium | Design inventory management for millions of SKUs |
| Search | High | Design product search with auto-complete and filters |
| Recommendation Engine | High | Design "Customers who bought this also bought..." |
| Content Delivery | Medium | Design a CDN for product images |
| Payment System | Medium | Design a payment gateway (highly available, consistent) |

**Key Principle**: Discuss **eventual consistency** vs **strong consistency** in context of e-commerce.

### ML/AI Questions Asked

| Topic | Frequency | Details |
|-------|-----------|---------|
| Recommendation Systems | Very High | Collaborative filtering, item-to-item, matrix factorization |
| ML Fundamentals | High | Overfitting, cross-validation, feature importance |
| Search & Ranking | High | How does Amazon Search rank products? Learning-to-Rank |
| NLP | Medium | Product categorization, sentiment on reviews |
| Anomaly Detection | Medium | Fraud detection for payments |
| Time Series | Medium | Demand forecasting, inventory planning |
| Reinforcement Learning | Low | Dynamic pricing basics |
| Personalization | High | Contextual bandits, multi-armed bandits for A/B testing |
| Computer Vision | Medium | Product image classification, style matching |

### Amazon Leadership Principles (Must-Know)

| LP # | Principle | How to apply in interviews |
|------|-----------|---------------------------|
| 1 | Customer Obsession | Start every design with "What does the customer need?" |
| 2 | Ownership | Take responsibility for the full lifecycle — "I own this end-to-end" |
| 3 | Invent and Simplify | Suggest creative simplifications in system design |
| 4 | Are Right, A Lot | Use data to support decisions, but admit when wrong |
| 5 | Learn and Be Curious | Show you researched new tech before proposing it |
| 6 | Hire and Develop the Best | Talk about mentoring juniors, raising the bar |
| 7 | Insist on the Highest Standards | Discuss code review, testing, quality gates |
| 8 | Think Big | Vision — "What would this look like at Amazon scale?" |
| 9 | Bias for Action | "I shipped it iteratively rather than waiting for perfection" |
| 10 | Frugality | Cost-conscious design decisions |
| 11 | Earn Trust | Be honest about tradeoffs, say "I don't know" when you don't |
| 12 | Dive Deep | Go beyond surface level — discuss metrics, logs, detailed architecture |
| 13 | Have Backbone; Disagree and Commit | Disagree respectfully, then commit to the team decision |
| 14 | Deliver Results | Always tie your answer back to outcomes |
| 15 | Strive to be Earth's Best Employer | Recent addition — focus on team culture, safety |
| 16 | Success and Scale Bring Broad Responsibility | Consider societal impact of design |

### Tips from Real Experiences

- **Prepare 8–10 stories** from your past that can flex across multiple LPs. Write them down before the interview.
- For every answer, explicitly name **which LP** you're demonstrating: "This reflects Customer Obsession because..."
- The **Bar Raiser** round is the most important. They have veto power. Be honest.
- Amazon OAs are tough. Practice LeetCode Medium/High frequency problems.
- For System Design, always **start with the business requirements** — "What does the customer need?" before any technical detail.
- **'Disagree and Commit'** is the most commonly misunderstood LP. Practice a story where you disagreed, gave your input, but fully committed once a decision was made.
- Expect **hostile/aggressive questioning** from some interviewers — it's intentional. Stay calm and collected.
- For "Tell me about a time you failed" — choose a real failure, show what you learned, and how you improved.
- **Use the STAR method** but be ready for follow-ups: "What was the impact in numbers?"
- **Amazon tends to ask **OOD (Object-Oriented Design)** ** as a separate round — not always, but be prepared.

### Sample Questions

1. **DSA**: Given an array of integers, return indices of the two numbers that add up to a target.
2. **DSA**: Implement a Least Recently Used (LRU) Cache.
3. **DSA**: Find the median of two sorted arrays.
4. **OOD**: Design an Amazon Locker (package delivery locker system). Classes, interfaces, edge cases.
5. **System Design**: Design Amazon's product recommendation system.
6. **System Design**: Design a scalable e-commerce checkout system that handles millions of Concurrent users.
7. **System Design**: Design a real-time inventory management system.
8. **ML**: Walk me through building a product recommendation system from scratch (data collection → deployment).
9. **ML**: How would you detect fraudulent transactions on Amazon Pay?
10. **LP Question**: Tell me about a time you went above and beyond for a customer. What was the situation and what was the result?
11. **LP Question**: Describe a situation where you had to disagree with your team. How did you handle it?
12. **LP Question**: Give an example of a difficult problem you solved by diving deep into details.

---

## 4. Meta (Facebook)

### Process

| Round | Type | Duration | Details |
|-------|------|----------|---------|
| Recruiter Screen | HR | 30 min | Background, process overview, prep guidance |
| Phone Screen | DSA | 45 min | 2 coding problems (Medium/Hard) on shared editor (CoderPad) |
| Onsite (Virtual or In-person) | 4 rounds | 45 min each | 2x DSA + 1 System Design + 1 Behavioral/Product Sense |
| Team Fit | Cross-functional | 45 min | Additional round for cross-team collaboration assessment |
| Final Debrief | Review | — | Recruiter consolidates feedback; offer decision |

**Total timeline**: 2–5 weeks (Meta tends to move fast)

### Most Asked DSA Patterns

| Pattern | Frequency | Example Problems |
|---------|-----------|-----------------|
| Arrays & Strings | Very High | 3Sum, Valid Palindrome, Multiply Strings, Longest Palindromic Substring |
| Trees | Very High | Binary Tree Right Side View, Lowest Common Ancestor, Validate BST |
| Dynamic Programming | Very High | Decode Ways, Word Break, Coin Change, Regular Expression Matching |
| Recursion / Backtracking | High | Subsets, Permutations, Combination Sum, Generate Parentheses |
| Graphs | Medium | Clone Graph, Number of Islands, Course Schedule |
| Intervals | Medium | Merge Intervals, Insert Interval |
| Binary Search | Medium | Search in Rotated Sorted Array, Find First/Last Position |
| Heaps | Medium | Top K Frequent Elements, K Closest Points to Origin |
| Linked Lists | Medium | Reverse Linked List (iterative + recursive), Merge K Sorted |

**What's unique for Meta**: Problems are often **variations of LeetCode top 100**. They rarely ask niche data structures. Focus on **speed and accuracy**.

### System Design Focus Areas

| Topic | Importance | Examples Asked |
|-------|------------|---------------|
| Social Networks | Very High | Design News Feed, Design Facebook Messenger, Design Instagram |
| Real-time Systems | High | Design a real-time chat system, Live video streaming |
| Feeds & Ranking | Very High | Design News Feed algorithm, Design content ranking |
| Photos/Media | High | Design a photo sharing system (like Instagram), Image storage |
| Search | Medium | Design Facebook Search (graph search) |
| Distributed Databases | Medium | Design a distributed time-series database for metrics |
| Recommendation | High | Design friend recommendation, content recommendation |
| Notifications | Medium | Design a push notification system at scale |

**Key Point**: Meta emphasizes **iteration speed** — discuss how you'd ship features incrementally.

### ML/AI Questions Asked

| Topic | Frequency | Details |
|-------|-----------|---------|
| Recommendation & Ranking | Very High | Feed ranking, friend suggestions, content recommendation |
| NLP | High | Hate speech detection, language translation, text summarization |
| Computer Vision | Medium | Photo tagging, object detection (for AR/VR) |
| Graph Neural Networks | Medium | Social graph mining, community detection |
| Deep Learning | High | Transformers, attention mechanisms (especially for ML/AI roles) |
| A/B Testing | Very High | Experimentation framework, statistical methods, novelty effects |
| Personalization | Very High | User embeddings, contextual features |
| Model Serving | High | Low-latency inference, feature stores, model compression |

### Tips from Real Experiences

- **Move fast.** Meta interviewers expect you to finish problems quickly. If you're stuck after 5 minutes, ask for a hint.
- The **Product Sense round** is unique — you need to understand **product metrics** (DAU, MAU, retention, engagement).
- For System Design: "How would you design Facebook's News Feed?" — start with the **algorithm** (how to rank stories), then the infrastructure.
- **Behavioral questions** are often tailored to Meta's values: "Move Fast", "Be Bold", "Focus on Impact".
- Prepare for **follow-up questions** that push the scale: "What happens at 1 billion users?"
- **META** (formerly Facebook) expects you to discuss tradeoffs openly and **iterate on design**.
- Practice DSA with a **strict time limit** — 20 minutes per medium problem, 35 for hard.
- **Write clean, readable code** with proper variable names. Meta uses CoderPad — no autocomplete.
- For design rounds, **calculate numbers** — QPS, storage, bandwidth estimates. They love back-of-envelope math.
- **Don't ignore test cases** — after writing code, walk through 2–3 test cases.

### Sample Questions

1. **DSA**: Given a binary tree, return the right side view (all nodes visible from right side).
2. **DSA**: Given a string s, find the longest palindromic substring.
3. **DSA**: Clone an undirected graph (each node has a label and list of neighbors).
4. **DSA**: Design a way to serialize and deserialize a binary tree.
5. **System Design**: Design Facebook News Feed — both the ranking algorithm and the serving infrastructure.
6. **System Design**: Design Instagram (photo upload, feed, stories, direct messaging).
7. **System Design**: Design a real-time chat application supporting 1 billion users.
8. **ML**: How does Facebook's News Feed ranking algorithm work? How would you improve it?
9. **ML**: Design a hate speech detection system for user comments.
10. **Product Sense**: Define a key metric for Instagram Stories. How would you improve it?
11. **Behavioral**: Tell me about a time you took a calculated risk. What was the outcome?
12. **Behavioral**: Describe a conflict with a teammate. How did you resolve it?

---

## 5. NVIDIA

### Process

| Round | Type | Duration | Details |
|-------|------|----------|---------|
| Recruiter Screen | HR | 30 min | Background, interest in AI/hardware, logistics |
| Technical Phone Screen | DSA + C++ | 45 min | 1–2 DSA problems in C++ or Python, pointers/memory questions |
| Onsite Loop | 5–6 rounds | 45 min each | ML Theory + DSA + System Design + C++ Deep Dive + Behavioral + Presentation |
| Technical Presentation | Research talk | 45 min | Present your past project/work to a panel (for experienced roles) |
| Hiring Manager | Deep dive | 45 min | Culture fit, domain expertise |

**Total timeline**: 3–8 weeks

### Most Asked DSA Patterns

| Pattern | Frequency | Example Problems |
|---------|-----------|-----------------|
| Arrays | Medium | Rotate Image, Product of Array Except Self |
| Trees | Medium | Binary Tree Maximum Path Sum, Symmetric Tree |
| Dynamic Programming | Medium | LCS, Matrix Chain Multiplication, Knapsack |
| Matrices | High | Spiral Matrix, Matrix Exponentiation, Matrix Multiplication |
| Graphs | Low-Medium | Shortest Path in Grid, Dijkstra |
| Linked Lists | Low | Reversing, merging |
| Recursion | Medium | Permutations, N-Queens |

**What's unique for NVIDIA**: DSA is **less intense** than FAANG but **C++ proficiency is rigorously tested**. Memory management, pointers, templates, CUDA parallelism.

### System Design Focus Areas

| Topic | Importance | Examples Asked |
|-------|------------|---------------|
| GPU Architecture | Very High | Design a memory hierarchy for GPU, explain CUDA cores |
| ML Training Pipelines | Very High | Design distributed training across GPUs |
| Inference Serving | Very High | Design a low-latency inference server (like Triton) |
| High-Performance Computing | Very High | Design a data pipeline for HPC workloads |
| Autonomous Driving Stack | High | Sensor fusion, perception pipeline, path planning |
| Video Processing | High | Design a real-time video processing pipeline |
| AI Infrastructure | Very High | Design a ML cluster: job scheduler, networking, storage |
| Simulation Systems | Medium | Design a physics simulation engine (like PhysX, Isaac Sim) |
| Memory Management | High | CUDA memory model, shared memory, coalesced access |

### ML/AI Questions Asked

| Topic | Frequency | Details |
|-------|-----------|---------|
| Deep Learning Theory | Very High | Backpropagation derivation, vanishing gradients, batch norm |
| CNN Architectures | Very High | ResNet, EfficientNet, how convolutions work on GPU |
| Transformers | Very High | Attention mechanism, multi-head attention, KV cache |
| CUDA Programming | Very High | Kernel launches, grid/block/thread hierarchy, shared memory |
| Model Optimization | Very High | Quantization (INT8, FP16), pruning, distillation |
| Distributed Training | Very High | Data parallelism, model parallelism, pipeline parallelism |
| TensorRT | High | Graph optimization, layer fusion, precision calibration |
| Computer Vision | Very High | Object detection (YOLO, Faster R-CNN), segmentation (UNet, Mask R-CNN) |
| NLP | Medium | BERT, GPT — architecture details, training process |
| Reinforcement Learning | Medium | DQN, PPO, applications in robotics/simulations |
| GPU Memory Optimization | Very High | Tiling, kernel fusion, memory coalescing |
| Numerical Stability | High | Mixed precision training, gradient scaling, loss scaling |

### Tips from Real Experiences

- **C++ is non-negotiable.** Be comfortable with modern C++ (11/14/17): smart pointers, move semantics, templates, RAII.
- Know **CUDA basics**: `cudaMalloc`, `cudaMemcpy`, kernel launch syntax, thread hierarchy
- Understand **GPU memory hierarchy**: global memory → shared memory → registers (latency differences).
- Be ready to **derive backpropagation** for a simple network (MLP or CNN) on a whiteboard.
- NVIDIA values **domain expertise**. If you're applying for autonomous vehicles, know perception stacks.
- For ML research roles, **publications in top venues (NeurIPS, CVPR, ICML, ICLR)** are highly valued.
- System Design questions often involve **memory bandwidth calculations** — bring a calculator mindset.
- **"Why NVIDIA?"** — have a genuine answer about AI/CUDA/accelerated computing.
- NVIDIA culture is **academic-leaning** — many PhDs. Show intellectual curiosity.
- For hardware-near roles, know **how to optimize memory access patterns** (coalescing, bank conflicts).

### Sample Questions

1. **C++**: Implement a Matrix class with template, move constructor, operator overloading. Optimize for cache locality.
2. **CUDA**: Write a CUDA kernel for vector addition. Explain grid-stride loops and memory coalescing.
3. **CUDA**: How would you implement a matrix multiplication kernel using tiled shared memory?
4. **DL**: Derive backpropagation for a 2-layer neural network with ReLU and cross-entropy loss.
5. **DL**: Explain the Transformer architecture. How is self-attention computed? Where does the KV cache come in?
6. **System Design**: Design a distributed training system for a 175B parameter model across 1000 GPUs.
7. **System Design**: Design a real-time object detection pipeline for autonomous vehicles (cameras → inference → control).
8. **System Design**: Design Triton Inference Server architecture — how does it handle multiple models, multiple GPUs, dynamic batching?
9. **ML**: How would you quantize a ResNet-50 from FP32 to INT8 with minimal accuracy loss?
10. **ML**: Explain the differences between data parallelism, model parallelism, and pipeline parallelism. When would you use each?
11. **Behavioral**: Tell me about a project where you had to optimize performance significantly. What was the bottleneck and how did you fix it?
12. **Behavioral**: How do you stay up to date with the latest research in deep learning?

---

## 6. Apple

### Process

| Round | Type | Duration | Details |
|-------|------|----------|---------|
| Recruiter Screen | HR | 30 min | Background, role alignment, Apple values overview |
| Phone Screen | Technical | 45 min | DSA + Role-specific domain questions |
| Onsite Loop | 6–7 rounds | 45–60 min each | Extensive — 2–3 DSA + 1–2 System Design + 1 Domain Expertise + 1 Behavioral + 1 Director/Manager |
| Director Round | Leadership | 45 min | Strategic thinking, cultural add |
| Hiring Manager Wrap-up | Closing | 30 min | Clarifications, questions about team |

**Total timeline**: 4–10 weeks (Apple takes longer)

### Most Asked DSA Patterns

| Pattern | Frequency | Example Problems |
|---------|-----------|-----------------|
| Arrays & Strings | Very High | Two Sum, Longest Substring Without Repeats, String Compression |
| Trees | High | Symmetric Tree, Flatten Binary Tree, Build Tree from Traversal |
| Dynamic Programming | High | House Robber, Max Product Subarray, Palindromic Substrings |
| Recursion | Medium | Permutations, Sudoku Solver |
| HashMaps | Medium | Group Anagrams, Top K Frequent Elements |
| Sorting & Searching | Medium | Find in Rotated Array, Kth Largest Element |
| Linked Lists | Medium | Copy List with Random Pointer, Intersection of Two Lists |
| Graphs | Low-Medium | Word Ladder, Evaluate Division |

**What's unique for Apple**: DSA is important but **domain knowledge often carries equal weight**. If you're applying for iOS, expect Swift/ObjC questions. For hardware, expect embedded C.

### System Design Focus Areas

| Topic | Importance | Examples Asked |
|-------|------------|---------------|
| Consumer-Scale Systems | Very High | Design iCloud, Design Apple Music, Design App Store |
| Real-time OS | Medium | Design a task scheduler for iOS (for embedded roles) |
| Privacy & Security | Very High | Design end-to-end encryption for iMessage, Differential Privacy |
| Battery Optimization | Very High | Design a battery-efficient location tracking system |
| Hardware-Software Co-design | High | How does the Neural Engine work? Design a chip-optimized ML pipeline |
| Media Processing | High | Design a video/audio processing pipeline (like Final Cut Pro) |
| Sensor Fusion | Medium | Design an AR tracking system (combining camera, gyro, accelerometer) |
| Distributed Sync | High | Design a sync system across devices (iCloud sync) |
| Push Notifications | Medium | Design Apple Push Notification Service (APNs) at scale |

**Apple Watch**: Also be prepared for wearables-specific system design.

### ML/AI Questions Asked

| Topic | Frequency | Details |
|-------|-----------|---------|
| On-device ML | Very High | Core ML, model compression for on-device inference |
| Computer Vision | Very High | FaceID, object detection, image segmentation |
| NLP | High | Siri, text-to-speech, language models on-device |
| Privacy-preserving ML | Very High | Federated learning, differential privacy (Apple's big focus) |
| AR/VR | Medium | Scene understanding, plane detection, hand tracking (Vision Pro) |
| Recommender Systems | Medium | App Store recommendations, Siri suggestions |
| Speech Recognition | High | ASR models, beam search decoding |

### Tips from Real Experiences

- **Passion for craft** matters at Apple. They want people who care about **details**, **design**, and **user experience**.
- For DSA, **don't just solve it — solve it elegantly** and handle every edge case.
- Apple values **product-oriented thinking**. Connect technical decisions to user experience.
- For senior roles, there's often a **domain expert round** where they drill into your previous work.
- **Privacy is non-negotiable.** Every design should consider: "How does this affect user privacy?"
- Apple has a **secrecy culture** — don't ask about unannounced products.
- Be ready to **debate technical tradeoffs** with interviewers. They respect strong opinions, weakly held.
- **"Why Apple?"** — talk about products you love and why you care about the user experience.
- Onsite is **exhausting** (6+ rounds). Pace yourself — bring snacks, stay hydrated.
- Many Apple interviewers ask **iOS/Swift/ObjC-specific questions** for software engineer roles.

### Sample Questions

1. **DSA**: Given a string, compress it using the counts of repeated characters (e.g., "aabcccccaaa" → "a2b1c5a3").
2. **DSA**: Implement a function to determine if a binary tree is symmetric around its center.
3. **DSA**: Build a tree from inorder and postorder traversal arrays.
4. **System Design**: Design iCloud Drive — sync files across devices with conflict resolution.
5. **System Design**: Design Apple Maps — real-time traffic, routing, Points of Interest.
6. **System Design**: Design the Photos app — face detection, scene classification, smart albums, iCloud sync.
7. **ML**: How would you train a face recognition model that runs on-device? Address privacy.
8. **ML**: Explain federated learning. How would you implement it for keyboard autocomplete?
9. **ML**: Design a system for Siri to understand natural language queries about the weather.
10. **Domain**: Explain how you'd optimize an image processing algorithm for the Apple Neural Engine.
11. **Behavioral**: Tell me about a time you had to push back on a feature request because it compromised user privacy.
12. **Behavioral**: Describe a product you worked on. What was your specific contribution?

---

## 7. Atlassian

### Process

| Round | Type | Duration | Details |
|-------|------|----------|---------|
| Recruiter Screen | HR | 30 min | Role discussion, culture, logistics |
| Phone Screen | DSA | 45 min | 1–2 LeetCode Medium problems |
| Onsite Loop | 4 rounds | 45 min each | 1x DSA + 1x System Design + 1x API Design + 1x Behavioral (Values) |
| System Design Deep Dive | — | 45 min | For senior roles — more depth than standard design |
| Values Round | Behavioral | 45 min | "Don't #@!% the Customer", "Play as a Team", "Build with Heart and Balance" |

**Total timeline**: 2–5 weeks

**Atlassian Values** (Know these):

| Value | Meaning | How to show in interview |
|-------|---------|-------------------------|
| Don't #@!% the Customer | Customer-first decisions | Discuss user impact of every technical choice |
| Play as a Team | Collaboration, no ego | Highlight cross-team work, mentorship |
| Build with Heart and Balance | Sustainable pace, quality | Talk about work-life balance, avoiding burnout |
| Open Company, No Bullshit | Transparency, direct communication | Be honest about failures, use data |
| Be the Change You Seek | Proactive improvement | Show you take initiative beyond your role |

### Most Asked DSA Patterns

| Pattern | Frequency | Example Problems |
|---------|-----------|-----------------|
| Arrays & Strings | Very High | Two Sum, Group Anagrams, Longest Substring |
| Trees | High | Symmetric Tree, Level Order Traversal, LCA |
| Dynamic Programming | Medium | Maximum Subarray, Climbing Stairs, Coin Change |
| Linked Lists | Medium | Merge Two Sorted Lists, Remove Nth Node from End |
| Sorting & Searching | Medium | Merge Intervals, Find Peak Element |
| Recursion | Medium | Generate Parentheses, Subsets |
| Stack/Queue | Medium | Valid Parentheses, Daily Temperatures |

**What's unique for Atlassian**: Questions are generally **LeetCode Medium** difficulty. They emphasize **clean code and practical solutions** rather than competitive programming tricks.

### System Design Focus Areas

| Topic | Importance | Examples Asked |
|-------|------------|---------------|
| SaaS Multi-Tenancy | Very High | Design a multi-tenant architecture for Jira |
| API Design | Very High | Design REST/graphQL APIs for a project management tool |
| Real-time Collaboration | High | Design a real-time collaborative editing feature (like Confluence) |
| Plugin/Extension Systems | High | Design a marketplace and plugin architecture (like Atlassian Marketplace) |
| Search | High | Design a search feature across projects (Jira issue search) |
| Notification Systems | High | Design an email/push notification system (like Jira notifications) |
| Webhook Systems | Medium | Design a webhook delivery system (guaranteed delivery, retries) |
| File Sharing | Medium | Design a file attachment system with versioning |
| Authentication | Medium | Design SSO/OAuth integration for enterprise customers |

### ML/AI Questions Asked

| Topic | Frequency | Details |
|-------|-----------|---------|
| NLP | High | Text classification for issue categorization, sentiment on tickets |
| Recommendation | Medium | Suggesting assignees for tasks, related issues |
| Predictive Analytics | High | Predicting sprint completion, bug resolution time |
| Search Ranking | Medium | Ranking issues by relevance in search results |
| AI in Dev Tools | High | Smart code review suggestions, automated bug triaging |
| Time Series | Medium | Sprint velocity forecasting |

### Tips from Real Experiences

- Atlassian has a **relaxed, friendly** interview culture. Interviewers are helpful, not adversarial.
- The **API Design round** is unique — practice designing REST/GraphQL APIs with proper error handling, pagination, and rate limiting.
- **Values are taken seriously.** Every answer should reflect "Don't #@!% the Customer" or "Play as a Team".
- For System Design, Atlassian focuses on **practical scale** (thousands to millions of users), not just FAANG-level billions.
- **Product awareness**: Know Jira, Confluence, Bitbucket, Trello. Be able to critique and suggest improvements.
- Expect questions about **database schema design** — they love designing the schema for a project management tool.
- **No bullshit culture** — if you don't know something, say it. They respect honesty.
- For DSA, **write real compilable code**. Pseudo-code is frowned upon.
- Atlassian values **sustainable pace** — don't glorify overwork. "Build with Heart and Balance."

### Sample Questions

1. **DSA**: Given a string containing just '(', ')', '{', '}', '[', ']', determine if it is valid.
2. **DSA**: Merge two sorted linked lists and return the sorted result.
3. **DSA**: Find the maximum sum of any contiguous subarray (Kadane's algorithm).
4. **API Design**: Design a RESTful API for Jira issues — CRUD, filtering, sorting, pagination.
5. **API Design**: Design a GraphQL schema for a project management tool (Projects, Tasks, Users, Comments).
6. **System Design**: Design a multi-tenant SaaS architecture for Confluence (one codebase, different organizations).
7. **System Design**: Design a real-time collaborative editing feature for Confluence pages.
8. **System Design**: Design the notification system for Jira (email, Slack, in-app).
9. **ML**: How would you build a model to predict which issues will miss their sprint deadline?
10. **ML**: Design a system for automatically assigning incoming bugs to the right developer.
11. **Values**: Tell me about a time you had to make a decision that prioritized customer experience over engineering convenience.
12. **Values**: Describe a situation where you had to balance feature velocity with code quality.

---

## 8. Uber

### Process

| Round | Type | Duration | Details |
|-------|------|----------|---------|
| Recruiter Screen | HR | 30 min | Background, role, Uber's values |
| Online Assessment (OA) | DSA | 60 min | 2–3 LeetCode Medium problems on HackerRank/CoderPad |
| Phone Screen | DSA/Design | 45 min | 1 coding problem + 1 light design discussion |
| Onsite Loop | 4–5 rounds | 45 min each | 2x DSA + 1 System Design + 1 Behavioral + 1 Product Sense |
| Hiring Manager | Final round | 45 min | Team matching, strategy, culture fit |

**Total timeline**: 3–6 weeks

### Most Asked DSA Patterns

| Pattern | Frequency | Example Problems |
|---------|-----------|-----------------|
| Arrays & Strings | Very High | Two Sum, Group Anagrams, Minimum Window Substring |
| Trees | High | Level Order Traversal, Valid BST, Binary Tree Path Sum |
| Graphs | Very High | Word Ladder, Course Schedule II, Minimum Height Trees |
| Dynamic Programming | High | Longest Increasing Subsequence, Unique Paths, Maximum Subarray |
| Recursion/Backtracking | Medium | Letter Combinations, Permutations |
| Stacks & Queues | Medium | Min Stack, LFU Cache, Sliding Window Maximum |
| Heaps | Medium | K Closest Points, Top K Frequent Words |
| Design (OOD) | Medium | Design Uber Ride (classes), Design a Parking Lot |

**What's unique for Uber**: Real-time, location-based problems. Expect questions about **geospatial data**, **graph algorithms**, **shortest paths**, and **matching algorithms**.

### System Design Focus Areas

| Topic | Importance | Examples Asked |
|-------|------------|---------------|
| Ride-hailing | Very High | Design Uber — matching, pricing, ETA, payments |
| Real-time Systems | Very High | Design real-time driver location tracking |
| Geospatial Indexing | Very High | How to store and query millions of driver locations (quadtree, geohash, S2) |
| Matching Algorithm | Very High | Design a driver-rider matching system (bipartite matching, nearest neighbor) |
| Dynamic Pricing | Very High | Design a surge pricing system (supply/demand elasticity) |
| ETA/Prediction | High | Predict ETA using historical data + real-time traffic |
| Routing/Navigation | High | Design a map routing engine (Dijkstra, A* with traffic data) |
| Food Delivery | High | Design Uber Eats — restaurant mgmt, order assignment, delivery tracking |
| Payment Systems | Medium | Payment processing, fraud detection, dispute resolution |
| Distributed Logging | Medium | Trace a ride request across 50 microservices |
| Event-driven Architecture | Medium | Pub/sub for ride state changes |
| Monitoring & Alerting | Medium | Real-time dashboards for ride metrics |

### ML/AI Questions Asked

| Topic | Frequency | Details |
|-------|-----------|---------|
| ETA Prediction | Very High | Regression models, gradient boosting, feature engineering |
| Dynamic Pricing | Very High | Demand forecasting, elasticity models, reinforcement learning |
| Matching Optimization | Very High | Assignment algorithms (Hungarian algorithm, greedy with constraints) |
| Recommendation | Medium | Suggesting destinations, restaurant recommendations (Uber Eats) |
| Fraud Detection | High | Real-time anomaly detection for payments & accounts |
| NLP | Medium | Sentiment on driver/rater reviews |
| Computer Vision | Medium | Document verification (driver's license checks) |
| Route Optimization | Very High | Multi-stop route optimization, vehicle routing problem (VRP) |
| Time Series Forecasting | High | Demand prediction for driver allocation |

### Tips from Real Experiences

- **Geospatial awareness** is key. Know geohashing, quadtrees, k-d trees, and spatial indexing.
- Uber interviews focus on **real-world impact** — connect every answer to customer experience (rider or driver).
- For System Design, **don't ignore the physical world**. Uber deals with real people, real traffic, real ETA.
- **Pricing questions** are common. Understand microeconomics: supply, demand, surge, elasticity.
- Uber uses CoderPad/HackerRank with video. Practice writing code without autocomplete.
- The **Product Sense round** evaluates business acumen — how would you improve a metric like ETA accuracy?
- **Uber's values**: "We Do the Right Thing", "We Believe in Constructive Debate", "We Build Globally".
- For the matching system, discuss **tradeoffs**: wait time vs detour, driver satisfaction vs rider satisfaction.
- **Past Uber interviewers report a tough system design round**. Practice the classic "Design Uber" at least 3 times.
- **Be ready for follow-ups**: "How does your design handle a flash crowd (NYE concert ending)?"

### Sample Questions

1. **DSA**: Implement a function to find the shortest path between two nodes in a weighted graph (Dijkstra).
2. **DSA**: Given a 2D grid of 1s (land) and 0s (water), find the number of islands. Then extend to find the largest island.
3. **DSA**: Design a data structure to store and query points in 2D space (Location) that supports nearest neighbor queries.
4. **System Design**: Design Uber's ride-matching system. How do you pair a rider with the nearest available driver?
5. **System Design**: Design Uber Eats — restaurant onboarding, menu management, order flow, delivery assignment, real-time tracking.
6. **System Design**: Design Uber's surge pricing algorithm. How do you calculate the multiplier in real-time?
7. **System Design**: Design a real-time ETA prediction system for Uber rides.
8. **ML**: Build an ETA prediction model. What features would you use? How do you handle real-time traffic data?
9. **ML**: Design a fraud detection system for Uber payments (rider disputes, fake accounts, stolen cards).
10. **Product**: You notice rider retention drops when drivers take too long to arrive. How would you address this with product and technical changes?
11. **Product**: How would you measure the success of Uber Pool? What tradeoffs exist between matching efficiency and rider experience?
12. **Behavioral**: Tell me about a time you had to make a decision with incomplete data. What did you do?

---

## 9. Flipkart / Myntra (Indian E-Commerce)

### Process

| Round | Type | Duration | Details |
|-------|------|----------|---------|
| Recruiter Screen | HR | 20 min | Background, role, compensation expectations |
| Online Assessment | DSA + Aptitude | 90–120 min | 3–4 DSA problems + SQL + sometimes System Design MCQ |
| Technical Round 1 | DSA | 45 min | Medium/Hard LeetCode problems — depth-oriented |
| Technical Round 2 | DSA + DS/Algo | 45 min | Another coding round with different patterns |
| System Design | Design | 60 min | Design a scalable e-commerce system |
| ML/AI Round | ML | 45 min | ML fundamentals + domain-specific design (ML roles) |
| Hiring Manager | Cultural + Leadership | 45 min | Experience, problem-solving approach, ownership |
| HR Round | Compensation | 30 min | Offer negotiation, benefits, start date |

**Total timeline**: 2–5 weeks

**Note**: Myntra interviews follow the same pattern but may emphasize fashion/lifestyle domain knowledge.

### Most Asked DSA Patterns

| Pattern | Frequency | Example Problems |
|---------|-----------|-----------------|
| Arrays & Strings | Very High | 3Sum, Subarray Sum Equals K, Minimum Window Substring |
| Trees | High | LCA, Level Order, Serialize/Deserialize, Max Path Sum |
| Dynamic Programming | Very High | Knapsack, Longest Common Subsequence, Edit Distance, Coin Change |
| Graphs | High | Course Schedule (topological), Number of Islands, Dijkstra |
| Linked Lists | Medium | Merge K Sorted Lists, Clone a Linked List with Random Pointer |
| Stacks & Queues | High | Next Greater Element, LRU Cache, Sliding Window Maximum |
| Binary Search | High | Search in Rotated Array, Median of Two Sorted Arrays |
| Greedy | Medium | Activity Selection, Jump Game, Minimum Platforms |
| Recursion | Medium | Subsets, Permutations, Combination Sum |

**What's unique for Flipkart**: They ask **more DP questions than most other Indian companies**. Also expect **SQL queries** (JOINs, aggregations, window functions).

### System Design Focus Areas

| Topic | Importance | Examples Asked |
|-------|------------|---------------|
| E-commerce Platform | Very High | Design Flipkart.com — product catalog, cart, checkout, orders |
| Search | Very High | Design e-commerce search with faceted navigation |
| Recommendation | Very High | Design "Customers who bought this also bought" |
| Inventory Management | High | Design real-time inventory tracking for millions of SKUs |
| Logistics & Supply Chain | High | Design warehouse management, last-mile delivery |
| Payment Gateway | High | Design a payment system with multiple payment options |
| Order Processing | High | Design an order management system (OMS) |
| Large File Upload | Medium | Design image upload for product photos (CDN, resizing) |
| Flash Sales | Very High | Design a flash sale system that handles 10M users in 1 minute |
| Pricing Engine | Medium | Design a dynamic pricing engine |

**For Myntra-specific roles**, also expect:
- Fashion catalog management (hierarchical categories, attributes)
- Size chart / fit prediction
- Visual search (search by image)
- Try-on AR
- Trend forecasting

### ML/AI Questions Asked

| Topic | Frequency | Details |
|-------|-----------|---------|
| Recommendation Systems | Very High | Collaborative filtering, content-based, hybrid, scaling issues |
| Search & Ranking | Very High | How does Flipkart rank search results? Learning-to-rank |
| Demand Forecasting | High | Time series models, inventory planning |
| Pricing & Promotions | High | Price optimization, coupon targeting |
| Fraud Detection | High | Detecting fake reviews, payment fraud |
| Computer Vision | Medium | Product image classification (tag, color, style) |
| NLP | Medium | Search query understanding, synonym expansion |
| Customer Churn | Medium | Predicting user churn, retention strategies |
| A/B Testing | High | Experimental design, statistical significance, novelty effect |

### Tips from Real Experiences

- **Flipkart values ownership and hustle.** Show that you take end-to-end responsibility.
- For System Design, they love **"Design a flash sale"** — be prepared with a solid approach (rate limiting, pre-computation, caching, graceful degradation).
- **Expect follow-ups on scale**: "What happens when 10M users try to buy the same product?"
- **SQL proficiency** is a differentiator. Many candidates fail on SQL queries after good DSA performance.
- Flipkart's culture is **fast-paced and high ownership** — "There is no 'that's not my job'."
- For ML roles, **metrics matter** — how do you measure recommendation quality? (Precision@k, Recall@k, NDCG, MAP)
- **Domain-specific knowledge** for Myntra: fashion attributes, size systems (US/UK/EU), visual search tech.
- Practice **system design with a focus on Indian internet scale** — think about Reliance Jio traffic patterns.
- **Behavioral questions** often revolve around **conflict resolution**, **taking initiative**, and **handling failures**.
- For fresher roles, Flipkart often asks **"Design a class hierarchy for an e-commerce system"** (OOD).

### Sample Questions

1. **DSA**: Given two strings, find the length of their longest common subsequence.
2. **DSA**: You are given an array of points (xi, yi). Find the maximum number of points that lie on the same straight line.
3. **DSA**: Given a grid with obstacles (1 = obstacle, 0 = empty), find the number of unique paths from top-left to bottom-right.
4. **DSA**: Implement a priority queue from scratch using a heap.
5. **SQL**: Write a query to find the top 5 selling products each month, with their rank and revenue.
6. **System Design**: Design Flipkart.com — from product discovery to order delivery.
7. **System Design**: Design a flash sale system (like Big Billion Day). Handle 10M concurrent users trying to buy a limited-stock item.
8. **System Design**: Design a product search with faceted filters (category, brand, price range, rating).
9. **ML**: Design the "recommended for you" section on Flipkart's homepage. Discuss cold start, popularity bias, real-time updates.
10. **ML**: Build a demand forecasting model for inventory planning. What data would you use? How do you account for seasonality and promotions?
11. **ML**: Design a system to detect fraudulent product reviews.
12. **Behavioral**: Tell me about a time you went above and beyond to deliver a project under a tight deadline.

---

## 10. Startup (General)

### Process

| Round | Type | Duration | Details |
|-------|------|----------|---------|
| Founder/CTO Screen | Technical + Fit | 30 min | Quick call to assess basic competence and motivation |
| Take-home Assignment | Practical | 2–4 hours (24h) | Build a small feature, API, or full-stack app (varies) |
| Technical Deep Dive | Code Review + System Design | 60 min | Review your take-home, extend it, live coding |
| Onsite (or Final Call) | Culture + Vision | 45 min | Founder/CTO: motivation, ownership, adaptability |
| Team Lunch/Coffee | Informal | 30 min | Casual interaction with potential teammates |

**Total timeline**: 5–14 days (startups move fast)

**Key differences from Big Tech**:
- Less emphasis on LeetCode DSA (though some startups still ask)
- More emphasis on **practical skills**: building real features, debugging, shipping fast
- **Take-home assignments are common** — usually more important than coding rounds
- You will meet the **founder/CTO directly** — impress them with your problem-solving attitude
- **Many hats** expected — you may be asked about DevOps, frontend, backend, and ML in the same interview

### Most Asked DSA Patterns (at startups that do ask)

| Pattern | Frequency | Example Problems |
|---------|-----------|-----------------|
| Arrays & Strings | High | Two Sum, Valid Anagram, Reverse String |
| Trees | Medium | Invert Tree, Max Depth, Level Order |
| Dynamic Programming | Low | Fibonacci, Climbing Stairs |
| HashMaps | Medium | Contains Duplicate, Group Anagrams |
| Two Pointers | Medium | 3Sum, Container With Most Water |

**Note for startups**: Many early-stage startups skip heavy DSA. Focus on **problem-solving approach** and **system design for your domain**.

### System Design Focus Areas

| Topic | Importance | Examples Asked |
|-------|------------|---------------|
| Full-Stack Architecture | Very High | Design a web app from frontend to database |
| MVP to Scale | Very High | How would you build a v1 that can evolve? Monolith vs microservices? |
| API Design | Very High | Build a RESTful API for a task management app |
| Database Schema Design | Very High | Design normalized tables for a common business domain |
| AWS / GCP Services | High | S3, Lambda, RDS, DynamoDB, CloudFront — which to use when? |
| CI/CD Pipeline | High | How would you automate tests and deployment? |
| Monitoring | Medium | What metrics matter for a startup? How to track them? |
| Cost Optimization | High | How do you keep AWS bills low as a startup? |
| Caching Strategy | Medium | When to introduce Redis? CDN strategy? |

### ML/AI Questions Asked

| Topic | Frequency | Details |
|-------|-----------|---------|
| Build/Integrate AI | High | Use LLM APIs (OpenAI, Claude), build a RAG pipeline |
| Data Pipelines | High | How to collect, clean, and store data for ML |
| Model Selection | Medium | When to use a simple model vs a deep learning model? |
| MLOps (Lightweight) | Medium | How to deploy and monitor a model in production |
| LLM Integration | Very High | Prompt engineering, retrieval-augmented generation (RAG), fine-tuning |
| Product Metrics | High | DAU, MAU, retention, churn — how to improve using ML |

### Tips from Real Experiences

- **Show scrappiness.** Startups don't need perfection — they need people who can ship.
- **Take-home assignments** are the most important part. Spend quality time on code quality, tests, and README.
- In the deep dive round, be ready to **defend your design decisions** and **accept feedback gracefully**.
- **Ownership is key.** Say things like: "I'll own this feature end-to-end, including deployment and monitoring."
- **Full-stack awareness**: Even if you're a backend engineer, know React basics, HTTP, REST, and databases.
- **Cost consciousness**: Startups care about AWS bills. Show you can architect with cost in mind.
- Be prepared to talk about **past projects with measurable impact** — "I built X, which increased Y by Z%."
- If you don't know something, say **"I don't know yet, but here's how I'd figure it out."**
- Startups value **speed of learning** over current knowledge. Show you can pick up new tech fast.
- **Ask smart questions**: About product roadmap, revenue model, team size, technical challenges.

### Sample Questions

1. **DSA**: Implement a rate limiter (token bucket algorithm) in your language of choice.
2. **DSA**: Given a log file with timestamps, find the busiest period in the day.
3. **Take-home assignment**: Build a simple URL shortener with a React frontend + Node.js/Express backend + SQLite/PostgreSQL. Include tests, Dockerfile, and README.
4. **Take-home assignment**: Build a REST API for a Todo app with user authentication, CRUD operations, and a simple frontend. Deploy it (Heroku, Vercel, or any free tier).
5. **System Design**: Design a SaaS product from scratch — user auth (JWT/OAuth), database (PostgreSQL vs NoSQL), frontend framework, deployment (AWS ECS vs Lambda vs Vercel), monitoring.
6. **System Design**: Design a real-time collaborative whiteboard (like Excalidraw / Miro). Start with MVP, then discuss real-time sync (WebSockets), persistence, and scaling.
7. **System Design**: Design a simple e-commerce backend with inventory, cart, and order management. How do you handle race conditions on checkout?
8. **LLM Integration**: Design a RAG (Retrieval-Augmented Generation) pipeline for a customer support chatbot. How do you chunk documents, create embeddings, and retrieve relevant context?
9. **ML**: You're a 10-person startup with a text-heavy product. How would you add a "smart search" feature using existing LLM APIs?
10. **Behavioral**: Tell me about a time you had to rapidly learn a new technology to ship a feature. How did you approach it?
11. **Behavioral**: The founder says "We need this feature live by Friday" but you know there are critical bugs. What do you do?
12. **Behavioral**: Describe a time you took initiative on something beyond your job description.

---

# General Preparation Resources

## Recommended Platforms for Practice

| Platform | Best For | Notes |
|----------|----------|-------|
| LeetCode | DSA patterns | Focus on Top Interview 150 + Company-specific problem lists |
| HackerRank | Language proficiency + SQL | Good for SQL practice |
| System Design Interview (Alex Xu) | System Design | Vol 1 + Vol 2 are must-read |
| Grokking the System Design Interview | System Design | Online course (Educative) |
| Pramp / Interviewing.io | Mock interviews | Practice with peers/ex-interviewers |
| GreatFrontEnd | Frontend + System Design | UI component design, frontend architecture |
| Exponent | Product sense | Product management style questions |

## Must-Have Books

| Book | Topics Covered |
|------|---------------|
| Cracking the Coding Interview (McDowell) | DSA fundamentals + strategy |
| System Design Interview (Alex Xu) | Distributed systems, scalability |
| Designing Data-Intensive Applications (Kleppmann) | Deep distributed systems theory |
| Introduction to Algorithms (CLRS) | Algorithm theory (for deep understanding) |
| Deep Learning (Goodfellow, Bengio, Courville) | ML/DL theory |
| Hands-On Machine Learning (Géron) | Practical ML implementation |

## Weekly Preparation Plan

### Phase 1: Foundation (Weeks 1–2)

| Day | Focus | Activity |
|-----|-------|----------|
| Mon | Arrays & Strings | 5 easy, 5 medium problems |
| Tue | Linked Lists | 5 medium problems + reversal techniques |
| Wed | Trees (BST, Binary Tree) | 5 medium problems + tree traversals |
| Thu | Recursion & Backtracking | 5 medium problems |
| Fri | System Design basics | Read Alex Xu Ch 1–3; design a URL shortener |
| Sat | Behavioral stories | Write 5 STAR stories covering different scenarios |
| Sun | Mock interview + review | Interview with peer; review weak patterns |

### Phase 2: Deep Dive (Weeks 3–4)

| Day | Focus | Activity |
|-----|-------|----------|
| Mon | Dynamic Programming | 5 DP patterns (Knapsack, LCS, LIS, Edit Distance) |
| Tue | Graphs | BFS/DFS, Topological Sort, Dijkstra, Union-Find |
| Wed | Heaps, Stacks, Queues | Priority queue problems, monotonic stack |
| Thu | System Design (scale) | Design Uber, Design Facebook News Feed |
| Fri | ML fundamentals | Bias-variance, backprop, CNN, Transformer |
| Sat | Company research + role prep | Study target company values, leadership principles |
| Sun | Full mock onsite | 4 rounds with timed breaks |

### Phase 3: Polish (Weeks 5–6)

| Day | Focus | Activity |
|-----|-------|----------|
| Mon | Company-specific DSA | Solve LeetCode company-tagged problems |
| Tue | Company-specific design | Rehearse design questions specific to target |
| Wed | Hard problems | Solve 5 LeetCode Hards with time pressure |
| Thu | API / OOD design | Design parking lot, ATM, vending machine |
| Fri | Behavioral deep dive | Rehearse stories aloud; record and review |
| Sat | Rest + light review | Review notes, flash cards, company values |
| Sun | Final mock + nerves | Full-length mock with feedback session |

## Company-Specific Last-Minute Cheatsheet

| Company | DSA Priority | Design Priority | Behavioral Key | Don't Forget |
|---------|--------------|-----------------|----------------|--------------|
| Google | DP, Graphs | Distributed systems | Googleyness (humility + curiosity) | Write compilable code |
| Microsoft | Arrays, Trees, Recursion | Microservices, Azure | Growth mindset | Handle edge cases |
| Amazon | Arrays, Strings, Trees | E-commerce, LPs | 16 Leadership Principles | Name LPs explicitly |
| Meta (FB) | Medium/Hard DSA | Feeds, Ranking, Real-time | Move Fast, Be Bold | Speed matters |
| NVIDIA | C++, CUDA, ML | GPU infra, Training systems | Intellectual curiosity | Derive backprop |
| Apple | Arrays, Strings, Trees | Privacy, On-device, Sync | Passion for craft, secrecy | Connect to UX |
| Atlassian | Clean Medium DSA | API design, Multi-tenant | "Don't #@!% the Customer" | Schema design |
| Uber | Graphs, Geospatial | Real-time, Pricing, Matching | Do the Right Thing | Spatial indexing |
| Flipkart | DP, Graph, SQL | E-commerce, Flash sale | Ownership, hustle | SQL proficiency |
| Startup | Practical full-stack | MVP → Scale, Cost | Scrappiness, ownership | Take-home quality |

---

*Prepared as part of the learning-playground placement preparation system. Last updated: July 2026.*
