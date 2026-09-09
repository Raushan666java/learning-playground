# Mock Interview Scripts — 4 Full Timed Rounds

> Reading Q&A files is not verbalizing answers. Each script below is a complete timed session
> with exact interviewer dialogue and sample candidate answers. Record yourself. Watch the
> recording immediately. Score with the rubric. Do NOT read answers during practice — produce them.

---

## Round 1 — DSA (45 minutes)

### Interviewer Script

**(Minutes 0-2) Introduction**

Interviewer: "Hi, I'm [name]. Today we will do a 45-minute coding round. I will give you
two problems. Please think out loud — explain your approach before coding. I am happy to
give hints if you get stuck. Do you have any questions before we start?"

**(Minutes 2-20) Problem 1 — Two Sum (Easy, 18 min)**

Interviewer: "Given an array of integers nums and an integer target, return the indices of
the two numbers that add up to target. You may assume there is exactly one solution, and you
may not use the same element twice. What is the brute force approach?"

Candidate (sample answer): "The brute force is nested loops checking every pair, O(n^2) time,
O(1) space. We can do better with a hash map — for each number, check if (target - num)
is already in the map. If yes, return both indices. If not, store num -> index in the map.
O(n) time, O(n) space."

Interviewer: "Good. Can you code that up?"

```python
def twoSum(nums: list[int], target: int) -> list[int]:
    seen = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i
    return []
```

Interviewer: "Now, how would you modify this for a sorted array?"

Candidate: "Two pointers — one at start, one at end. If sum is too small, move left pointer
right. If too large, move right pointer left. O(n) time, O(1) space."

```python
def twoSumSorted(nums: list[int], target: int) -> list[int]:
    left, right = 0, len(nums) - 1
    while left < right:
        current = nums[left] + nums[right]
        if current == target:
            return [left, right]
        elif current < target:
            left += 1
        else:
            right -= 1
    return []
```

Interviewer: "What is the time and space complexity?"

Candidate: "Both are O(n) time. Two Sum is O(n) space for the hash map. Two Sum Sorted is
O(1) space since we only use two pointers."

**(Minutes 20-42) Problem 2 — Container With Most Water (Medium, 22 min)**

Interviewer: "Given n non-negative integers where each represents a vertical line at position i
with height a[i], find two lines that together with the x-axis form a container that holds the
most water. What approach would you use?"

Candidate: "Brute force is O(n^2) — check every pair. The two-pointer approach works:
start with the widest container (left=0, right=n-1). The area is min(height[left], height[right])
* (right - left). Move the shorter pointer inward because moving the taller one cannot increase
the area — the shorter one is the bottleneck. O(n) time, O(1) space."

Interviewer: "Why is moving the shorter pointer always safe?"

Candidate: "If height[left] < height[right], any container with left fixed and right < current
right will have both a smaller width AND the height is capped by height[left], so the area
must be smaller. So we are not skipping any potentially better solution."

```python
def maxArea(height: list[int]) -> int:
    left, right = 0, len(height) - 1
    max_water = 0
    while left < right:
        width = right - left
        area = min(height[left], height[right]) * width
        max_water = max(max_water, area)
        if height[left] < height[right]:
            left += 1
        else:
            right -= 1
    return max_water
```

Interviewer: "Time and space?"

Candidate: "O(n) time — each pointer moves at most n times. O(1) space."

**(Minutes 42-45) Wrap-up**

Interviewer: "Any questions about the problems or the approach?"

Candidate: "For the container problem, could we optimize further if the heights had some
sorted property? And what if we needed to return the indices as well?"

### DSA Scoring Rubric

| Criterion | 0-3 |
|-----------|-----|
| Brute force first | 0: went straight to optimal, 1: mentioned but unclear, 2: explained clearly, 3: coded brute force AND optimal |
| Complexity stated unprompted | 0: never mentioned, 1: when asked, 2: stated after code, 3: stated before coding |
| Edge cases | 0: none, 1: mentioned when asked, 2: handled in code, 3: proactively discussed |
| Verbal walkthrough | 0: silent, 1: partial, 2: mostly clear, 3: explains before coding, during, after |

---

## Round 2 — System Design (45 minutes)

### Interviewer Script

**(Minutes 0-3) Introduction and Prompt**

Interviewer: "Hi, I am [name]. Today we will do a 45-minute system design interview. I will
give you a system to design. Take a minute to ask clarifying questions, then we will proceed
through requirements, estimation, design, deep dive, and tradeoffs. Ready?"

Interviewer: "Design a URL shortener service like bit.ly. It should handle 100 million
URLs created per month with 10:1 read-to-write ratio. Go."

**(Minutes 3-8) Requirements**

Candidate: "Let me clarify the scope. Functional requirements: create a short URL from a
long URL, redirect when someone visits the short URL, optional custom aliases, URL expiration.
Non-functional: 100M URLs/month = ~38 writes/sec average. Read-heavy: ~380 reads/sec average.
Peak: 3x = ~115 writes/sec, ~1140 reads/sec. p99 latency for redirect < 100ms. 99.9% uptime.
URLs must be durable."

Interviewer: "Good. What about analytics?"

Candidate: "Click tracking — count clicks, track geography, referrer. This can be async via
a message queue since it is not on the critical redirect path."

**(Minutes 8-14) Estimation and API**

Candidate: "Storage per year: 100M * 12 * 500 bytes = 600GB/year. With indexes: ~800GB.
ID space: 7-character base62 ID gives 62^7 = ~3.5 trillion unique URLs — more than enough."

API:
```
POST /v1/urls  { long_url, custom_alias?, ttl_hours? }
  -> 201 { short_url }
GET  /{short_code} -> 302 redirect
GET  /v1/urls/{short_code}/stats -> click count, geography
```

**(Minutes 14-30) Design**

Candidate draws:
- Load Balancer -> App Servers (stateless, 3+ replicas)
- Redis cache for hot short_code -> long_url lookups (TTL 24h)
- Primary database (PostgreSQL with key-value pattern: short_code -> long_url, metadata)
- Read replicas for read scaling
- Message queue (Kafka) for click event processing
- Analytics database (ClickHouse or time-series DB)

Interviewer: "How do you generate the short code?"

Candidate: "Three options: (1) hash the long URL and take first 7 chars — collision risk,
need retry. (2) Auto-increment ID encoded in base62 — sequential, predictable. (3) Pre-generate
IDs using a Snowflake-like generator or a dedicated ID service. I would go with option 3 —
pre-generate in batches, assign from a local queue. Avoids collision, no DB round-trip per
creation."

Interviewer: "What happens if two users create the same long URL?"

Candidate: "Deduplication: check if long_url already exists in a secondary index (hash ->
short_code). If yes, return existing short_code. This requires a unique index on long_url
or a separate dedup table."

**(Minutes 30-40) Deep Dive**

Interviewer: "How do you handle 10x more traffic — 1B URLs/month?"

Candidate: "Shard the database by short_code hash (uniform distribution across shards).
Cache hit rate should be > 90% for hot URLs. CDN can cache redirects for popular URLs.
App servers are stateless so horizontal scaling is trivial."

Interviewer: "What about cache invalidation when a URL expires?"

Candidate: "TTL-based expiration in Redis. When a short code is accessed and Redis has it,
check the expiration field. If expired, return 404. For proactive cleanup: a background job
scans and deletes expired entries from both Redis and the database."

**(Minutes 40-45) Tradeoffs and Wrap-up**

Candidate: "Tradeoffs: (1) Pre-generated IDs give fast creation but require an ID service.
(2) Redis caching gives fast reads but adds staleness risk if URL is deleted. (3) Sharding
gives horizontal scale but cross-shard queries are harder. For monitoring: QPS, redirect
latency p99, cache hit rate, error rate. If I had more time, I would add abuse detection
and rate limiting per IP."

### System Design Scoring Rubric

| Criterion | 0-5 |
|-----------|-----|
| Structure (7-step framework) | 0: no structure, 5: natural flow through all steps |
| Estimation | 0: no math, 5: correct arithmetic, peak, storage |
| Data model | 0: no model, 5: appropriate DB, sharding, replication |
| Deep dive | 0: no bottlenecks, 5: 2-3 bottlenecks with tradeoffs |
| Communication | 0: long silences, 5: clear, numbers, invites feedback |

---

## Round 3 — ML Interview (30 minutes)

### Interviewer Script

**(Minutes 0-2) Introduction**

Interviewer: "Hi, I am [name]. Today we will cover machine learning fundamentals and one
derivation. Feel free to use the whiteboard. Ready?"

**(Minutes 2-10) ML Fundamentals**

Interviewer: "You have a credit card fraud detection dataset. 0.1% of transactions are fraud.
Walk me through building a model — data, features, model choice, evaluation."

Candidate: "This is a binary classification problem with extreme class imbalance.

Data: 100M transactions/year, features per transaction: amount, merchant category, time of day,
country, card-present flag, distance from last transaction, velocity (count in last 1h, 24h).
I would compute rolling window features via a streaming pipeline (Flink).

Model: XGBoost — handles tabular data well, fast inference (< 5ms), interpretable via SHAP.
Deep learning is overkill for tabular and harder to debug.

Class imbalance: fraud is 0.1% so accuracy is misleading. I would use PR-AUC as the primary
metric, with cost-sensitive learning (fraud_weight = 100). Threshold tuned to minimize expected
loss: FP_cost * FP_rate + FN_cost * FN_rate.

Evaluation: time-based split (train months 1-10, test month 11-12). Report PR-AUC, precision
and recall at the operating threshold, and false positive rate by card segment."

Interviewer: "Why not accuracy?"

Candidate: "A model that predicts 'not fraud' for everything gets 99.9% accuracy but catches
zero fraud. PR-AUC focuses on the minority class. For imbalanced data, precision-recall
trade-off is what matters."

**(Minutes 10-20) Derivation**

Interviewer: "Derive the gradient of the cross-entropy loss with softmax output."

Candidate writes on whiteboard:
```
Softmax: p_i = e^{z_i} / sum_j e^{z_j}
Loss: L = -log(p_k) where k is the true class

dL/dz_j = sum_i (dL/dp_i)(dp_i/dz_j)

dL/dp_k = -1/p_k, dL/dp_i = 0 for i != k

dp_i/dz_j = p_i(delta_ij - p_j)

dL/dz_j = (-1/p_k) * p_k * (delta_kj - p_j)
         = -(delta_kj - p_j)
         = p_j - delta_kj

Result: dL/dz = softmax(z) - one_hot(y)
```

Candidate: "The gradient is simply the prediction minus the label, which is the same error
signal pattern as logistic regression. This is numerically stable when implemented with the
log-sum-exp trick."

**(Minutes 20-28) Follow-ups**

Interviewer: "How does this extend to batch training?"

Candidate: "Average the gradients over the batch: dL/dz = (1/N) sum_i (p_i - y_i) * x_i.
The softmax is computed per-sample, then averaged."

Interviewer: "What if you add L2 regularization?"

Candidate: "Add lambda * ||w||^2 to the loss. The gradient becomes (p - y) + lambda * w.
This shrinks weights toward zero but never exactly zero — that is L1's property."

**(Minutes 28-30) Wrap-up**

Interviewer: "Any questions?"

Candidate: "How does your team handle concept drift in production models?"

### ML Scoring Rubric

| Criterion | 0-5 |
|-----------|-----|
| Math correctness | 0: wrong derivation, 5: complete with correct chain rule |
| Applied reasoning | 0: only definitions, 5: concrete numbers, tradeoffs, production |
| Structure | 0: rambling, 5: clear framework (data, model, eval, deploy) |
| Conciseness | 0: > 60s per answer, 5: complete in < 45s |

---

## Round 4 — Behavioral (30 minutes)

### Interviewer Script

**(Minutes 0-3) Introduction**

Interviewer: "Hi, I am [name]. This is a behavioral round. I will ask about your experiences
and how you handle challenges. STAR format is great — Situation, Task, Action, Result."

**(Minutes 3-12) Tell me about a time a model performed badly in production**

Candidate (sample STAR answer):

Situation: "In my capstone project, I deployed a RAG search system. After initial testing with
high accuracy, I noticed during a beta test that the faithfulness score dropped from 4.2/5 to
3.1/5 over two weeks."

Task: "I needed to diagnose why the model was producing less grounded answers and fix it without
breaking the serving pipeline."

Action: "I added structured logging for retrieval scores and LLM output citations. I discovered
the embedding model was generating slightly different vectors after a library update — the
sentence tokenization changed, which shifted chunk boundaries. I rolled back the tokenizer
version, re-embedded the affected documents, and added a regression test that checks chunk
count consistency across library versions."

Result: "Faithfulness recovered to 4.3/5. The regression test now catches tokenizer-related
issues automatically. The total investigation took 3 hours and the fix was a 2-line version
pin."

**(Minutes 12-20) Tell me about a time you had to make a technical decision with incomplete info**

Candidate:

Situation: "I needed to choose a vector database for the RAG project. I had experience with
neither Qdrant, Milvus, nor Pinecone, and the deadline was 3 weeks away."

Task: "Pick the right database and justify the choice to my project partner."

Action: "I spent 4 hours reading benchmarks (ANN-benchmarks), pricing pages, and GitHub issues
for each. I created a decision matrix: Qdrant scored best on Docker simplicity, pricing (free
self-hosted), and Python client quality. Milvus was better for massive scale but overkill for
100K chunks. Pinecone was easiest but vendor lock-in. I chose Qdrant, documented the decision
in a README section, and built a prototype retrieval flow in 2 hours to validate."

Result: "Qdrant worked well — the project deployed without vector DB issues. The decision
matrix is still in the README and I referenced it in 2 interviews."

**(Minutes 20-27) Where do you see AI in 2 years?**

Candidate: "I think we will see a shift from prompt-based reasoning to tool-use agents that
plan multi-step workflows. The models are already good enough at single-step reasoning — the
gap is reliable tool calling and error recovery. I am building projects in that direction,
like the n8n automation workflows and the agent frameworks."

**(Minutes 27-30) Why should we hire you?**

Candidate: "I have built production ML systems end-to-end: data pipeline, model training,
serving, evaluation, deployment. I can bridge the gap between research and product. I am
specifically strong in LLM applications — RAG, evaluation, and serving — which is where most
teams need help right now."

### Behavioral Scoring Rubric

| Criterion | 0-5 |
|-----------|-----|
| STAR structure | 0: no structure, 5: clear S-T-A-R with specific numbers |
| Self-awareness | 0: blame others, 5: owns mistakes, shows learning |
| Technical depth | 0: surface level, 5: specific tools, metrics, decisions |
| Cultural fit | 0: generic, 5: shows curiosity, ownership, collaboration |

---

## Scoring Rubric (all rounds combined, 0-100)

| Criterion | Weight | Self | Partner |
|-----------|--------|------|---------|
| Accuracy (correct facts/math/code) | 30 | | |
| Depth (derivations, applied reasoning) | 25 | | |
| Structure and communication | 20 | | |
| Trade-offs and failure modes named | 15 | | |
| Code quality (DSA: correct, edge cases, complexity) | 10 | | |
| **Total** | 100 | | |

Target progression: Mock 1 <= 55, Mock 7 >= 80. If any criterion scores below 60% of its
weight, that becomes your next day's specific study target.
