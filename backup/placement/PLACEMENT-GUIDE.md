# Complete Placement Preparation Guide (60 LPA)

> End-to-end playbook to crack Senior AI Engineer, Staff Engineer, or Tech Lead roles. This is the single document you follow from Day 1 to Offer.

---

## Full Timeline Overview

| Phase | Weeks | Focus | Daily Hours | Key Deliverable |
|-------|-------|-------|-------------|-----------------|
| 1: Foundation | 1-4 | Core CS, Python, SQL, DSA intro, Git | 8-10 | 60 DSA problems, modules 00-04 |
| 2: Backend | 5-8 | FastAPI, Docker, System Design | 8-10 | First project deployed, 120 DSA |
| 3: AI/ML Core | 9-16 | ML, DL, NLP, LLMs, RAG, Agents | 8-10 | Capstone started, 230 DSA |
| 4: Advanced | 17-24 | Fine-tuning, MLOps, Security, Eval | 8-10 | Capstone deployed, 280 DSA |
| 5: Interview Push | 25-32 | Projects, Portfolio, Mocks, Apply | 10-12 | 300+ DSA, 5+ offers |

---

## Phase 1: Foundation (Week 1-4)

### DSA (Daily 2 hours)

```
Day 1-3:   Arrays, Strings, Two Pointers (6 problems/day)
Day 4-6:   Sliding Window, Hash Maps (6 problems/day)
Day 7-9:   Stacks, Queues, Linked Lists (5-6 problems/day)
Day 10-12: Trees — BST, Traversals, DFS/BFS (6 problems/day)
Day 13-14: Graphs — BFS, DFS, Topological Sort (5 problems/day)
Day 15-16: Dynamic Programming Basics (6 problems/day)
Day 17-18: Advanced DP (5 problems/day)
Day 19-20: System Design Basics + Weekly Review (3 problems + review)
```

Target: 60 problems solved. Focus on pattern recognition, not memorization. Log every problem in `solved-log.csv`.

### Python (Daily 1 hour)

```
Day 1-3:   Basics, OOP, Decorators, Context Managers
Day 4-5:   Generators, Iterators, __dunder__ methods
Day 6-7:   Threading, Multiprocessing, asyncio basics
Day 8-10:  Advanced — Metaclasses, Descriptors, ABCs
```

Reference: `01-python/books/oops-design-patterns-book.md` (825 lines covering all patterns).

### SQL (Daily 1 hour)

```
Day 1-2:   SELECT, WHERE, JOINs (INNER, LEFT, RIGHT, FULL)
Day 3-4:   GROUP BY, HAVING, Subqueries, EXISTS
Day 5-6:   Window Functions (ROW_NUMBER, RANK, LAG/LEAD), CTEs
Day 7:     Indexes, EXPLAIN, Query Optimization
```

Practice: `02-sql/practice/30-queries.sql`

### Aptitude (Daily 20 minutes)

Start from Day 1. Quant, logical reasoning, verbal. Use IndiaBix or similar.

---

## Phase 2: Backend and System Design (Week 5-8)

### FastAPI (Week 5)

```
Day 1-2:   REST basics, Pydantic validation, status codes
Day 3-4:   Dependency injection, JWT Authentication, middleware
Day 5-6:   SQLAlchemy ORM, async database patterns, migrations
Day 7:     Testing with pytest, error handling, rate limiting
Day 8:     Build: CRUD API with auth (practice/crud-api.py)
```

### Docker and Kubernetes (Week 6)

```
Day 1-2:   Docker basics, Dockerfile, docker-compose
Day 3-4:   Kubernetes basics — Pods, Deployments, Services, ConfigMaps
Day 5-6:   Cloud basics — AWS EC2, S3, Lambda OR GCP equivalent
Day 7:     CI/CD pipelines — GitHub Actions for Python projects
```

### System Design (Week 7-8)

```
Day 1-2:   Design Patterns, SOLID principles, LLD basics
Day 3-4:   LLD — Class diagrams, API contracts, database schema
Day 5-6:   HLD — Components, scaling, caching, load balancing
Day 7:     Practice: Design Twitter, WhatsApp, Uber (verbal walkthrough)
```

Target: 120 DSA problems total. First project deployed (FastAPI + Docker).

---

## Phase 3: AI/ML Core (Week 9-16)

### Machine Learning (Week 9-10)

```
Day 1-2:   Linear/Logistic Regression — math + implementation
Day 3:     Decision Trees, Random Forest — when to use, hyperparameters
Day 4:     SVM, KNN — kernel trick, distance metrics
Day 5:     K-Means, PCA — unsupervised, dimensionality reduction
Day 6:     Model Evaluation — precision, recall, F1, ROC, PR-AUC
Day 7:     Hyperparameter Tuning — grid search, random search, Bayesian
```

### Deep Learning and NLP (Week 11-12)

```
Day 1-2:   Neural Networks, PyTorch basics — tensors, autograd, nn.Module
Day 3-4:   CNN, Transfer Learning — ResNet, EfficientNet, fine-tuning
Day 5:     RNN, LSTM — sequence modeling, vanishing gradients
Day 6:     Transformers, Attention mechanism — self-attention, multi-head
Day 7:     Hugging Face, Tokenization — BPE, SentencePiece, fast tokenizers
```

### LLMs and RAG (Week 13-14)

```
Day 1-2:   LLM APIs — OpenAI, Claude, prompt engineering basics
Day 3-4:   Prompt Engineering Advanced — chain-of-thought, few-shot, system prompts
Day 5-6:   RAG Pipeline — chunking, embedding, retrieval, generation
Day 7:     Vector Databases — Pinecone, Qdrant, Weaviate, ChromaDB
```

### AI Agents (Week 15-16)

```
Day 1-2:   Agent Basics, Tool Use — ReAct loop, function calling
Day 3-4:   LangGraph, Multi-agent — orchestration, delegation
Day 5-6:   Memory, Planning — short-term, long-term, task decomposition
Day 7:     Production Agents — error handling, guardrails, monitoring
```

Target: 230 DSA problems. Start capstone RAG project.

---

## Phase 4: Advanced (Week 17-24)

### Fine-tuning (Week 17)

```
Day 1-2:   LoRA, QLoRA — when to fine-tune vs prompt engineer
Day 3-4:   PEFT methods — adapters, prefix tuning, prompt tuning
Day 5-6:   Fine-tuning LLMs — dataset prep, training loop, evaluation
Day 7:     Cost estimation — GPU math, when to use cloud vs local
```

### MLOps (Week 18-19)

```
Day 1-2:   Docker Advanced — multi-stage builds, optimization
Day 3-4:   Kubernetes Advanced — Helm, autoscaling, service mesh
Day 5-6:   CI/CD for ML — data versioning, model registry, canary deploys
Day 7:     Model Monitoring — drift detection, alerting, dashboards
```

### Cloud (Week 20-21)

```
Day 1-2:   AWS — EC2, S3, RDS, IAM
Day 3-4:   AWS — Lambda, SageMaker, Bedrock
Day 5-6:   GCP basics — Vertex AI, BigQuery ML
Day 7:     Infrastructure as Code — Terraform basics
```

### AI Security (Week 22)

```
Day 1-2:   Guardrails — input validation, output filtering
Day 3-4:   Adversarial attacks — prompt injection, data poisoning
Day 5-6:   Safety measures — RLHF, Constitutional AI, red-teaming
Day 7:     Compliance — GDPR, AI Act basics, responsible AI
```

### Statistics (Week 23-24)

```
Day 1-2:   Probability — Bayes theorem, distributions, CLT
Day 3-4:   Hypothesis Testing — p-values, confidence intervals, power
Day 5-6:   A/B Testing — design, sample size, CUPED, sequential testing
Day 7:     Bayesian Statistics — priors, posteriors, when to use
```

Target: 280 DSA problems. Capstone project deployed and live.

---

## Phase 5: Projects, Portfolio, and Interview (Week 25-32)

### Capstone Projects (Week 25-28)

```
Project 1: AI Document Chat (RAG) — see gap-closure/production-rag-spec.md
Project 2: AI Customer Support Agent — tool-use + escalation
Project 3: FastAPI + AI App — full-stack with auth + deployment
Project 4: Production Agentic AI System — multi-agent orchestration
```

### Portfolio (Week 29)

```
- GitHub profile: pin 3 projects, clean READMEs with architecture diagrams
- LinkedIn: headline with keywords, Open to Work, featured section
- Technical blog: 1-2 posts about capstone learnings
- Open source: 1 contribution to LangChain, LlamaIndex, or similar
```

### Interview Prep (Week 30-32)

```
- 500+ Interview Q&A (see interview/ folder)
- Mock interviews: weekly from Week 24, daily from Week 30
- Behavioral: 5 STAR stories polished
- Salary negotiation: scripts ready (see job-links.md)
- System design: 5+ designs practiced on whiteboard
```

---

## Weekly Checklist Template

Use this every week from Week 1 through Week 32:

```
WEEK [X] CHECKLIST

DSA
  [ ] Problems solved this week: ___  (target: see schedule)
  [ ] Solved-log updated
  [ ] Weak patterns identified

MODULE WORK
  [ ] Chapter reading complete
  [ ] Practice code written and tested
  [ ] Interview Q&A reviewed

PROJECTS
  [ ] Capstone progress: ___%
  [ ] New feature or bug fix shipped

APPLICATIONS (from Week 8+)
  [ ] Applications sent this week: ___
  [ ] Referral requests sent: ___
  [ ] Follow-ups sent: ___
  [ ] Responses received: ___

NETWORKING
  [ ] LinkedIn connections sent: ___
  [ ] Referral chats completed: ___

MOCKS (from Week 24+)
  [ ] Mock interview conducted: ___
  [ ] Score: ___/100
  [ ] Weaknesses identified: ___

WEEKLY REVIEW
  [ ] What went well:
  [ ] What to improve:
  [ ] Next week priority:
```

---

## The 3-Track Parallel Preparation

You run three tracks simultaneously. Each track has a daily minimum.

### Track A: DSA (2 hours daily, every day, Weeks 1-32)

Morning slot. Non-negotiable. Follow `gap-closure/dsa-daily-schedule.md`.

- Weeks 1-2: Arrays, Strings, Two Pointers, Sliding Window, Hash Maps
- Weeks 3-4: Trees, Graphs, DP, Backtracking
- Weeks 5-6: Hard problems, mock rounds
- Week 7+: Maintenance (3 problems/day) plus company-specific prep

### Track B: ML and AI (4 hours daily, Weeks 9-24)

Afternoon slot. Theory + code + projects.

- Weeks 9-12: ML, DL, NLP fundamentals
- Weeks 13-16: LLMs, RAG, Agents
- Weeks 17-24: Fine-tuning, MLOps, Security, Capstone

### Track C: Soft Skills (1 hour daily, Weeks 20-32)

Evening slot. Pitch practice, behavioral prep, communication.

- Daily: Recite 90-second pitch (2 min)
- Every other day: Verbal fire-drills (20 min)
- Weekly: Mock interview with peer (60-90 min)
- Weekly: Record yourself, review for filler words and pacing

---

## How to Run Your Own Mock Loop

### Finding Mock Partners

1. Post in AI/ML Telegram groups, Discord servers, or LinkedIn
2. Ask 3-5 classmates or colleagues to commit to weekly mocks
3. Alternate roles: interviewer and candidate each session
4. Use the scoring rubric from `gap-closure/mock-interview-day-2.md`

### Mock Session Format (90 minutes)

```
0-5 min:   Candidate intro (90-second pitch)
5-35 min:  DSA round (1 medium + 1 hard, verbal walkthrough)
35-65 min: ML or System Design (pick one, follow framework)
65-85 min: Behavioral (3 STAR questions)
85-90 min: Feedback exchange (score with rubric, name 2 strengths + 2 improvements)
```

### Post-Mock Protocol

1. Both parties fill in the scoring rubric independently
2. Compare scores, discuss discrepancies
3. Candidate writes 3 action items for the week
4. Schedule next mock before ending the call
5. Log the mock in `interview-tracker.md`

---

## Referral Strategy

### The Ladder Method

Do not ask for a referral cold. Build up to it:

1. Connection request with personalized note (1 sentence)
2. Engage with their posts for 1-2 weeks (thoughtful comments)
3. Ask for a 10-minute chat about their team (not about a job)
4. After the chat, mention you are applying and ask if they would refer

### Message Templates

**Step 1 — Connection Request:**
```
Hi [Name], I'm an AI engineer building production RAG systems. I saw your
post about [topic] and found it insightful. Would love to connect.
```

**Step 3 — Chat Request:**
```
Hi [Name], thanks for connecting! I'm preparing for AI engineering roles
and your work on [their project] at [Company] is exactly the kind of
impact I want to make. Could I get 10 minutes of your time to learn
about your team?
```

**Step 4 — Referral Ask (only after chat):**
```
Hi [Name], thanks again for the chat last week. I've applied for the
[Role] position at [Company]. Given what we discussed about my
background in [skill], would you be comfortable referring me? Happy
to share my resume.
```

---

## Application Volume Targets

| Phase | Weekly Applications | Weekly Referrals | Weekly Follow-ups |
|-------|--------------------|-----------------|--------------------|
| Week 4-8 (startup + service) | 20 | 5 | 5 |
| Week 9-16 (unicorns + AI-first) | 30 | 10 | 10 |
| Week 17-24 (all tiers) | 40 | 15 | 15 |
| Week 25-32 (targeted + FAANG) | 30 | 10 | 20 |

Total target by Week 32: 800-1000 applications, 150+ referral requests, 200+ follow-ups.

---

## Interview-Day Playbook

### Day Before

- [ ] Research the company: recent blog posts, product launches, tech stack (Glassdoor, company blog)
- [ ] Prepare 2 smart questions about their team and challenges
- [ ] Lay out clothes, charger, notepad, pen
- [ ] Set 2 alarms
- [ ] Review the role description one more time — match your bullets to their requirements
- [ ] Sleep 7+ hours

### Morning Of

- [ ] Light breakfast, no heavy caffeine
- [ ] Recite 90-second pitch out loud (2 times)
- [ ] Review your 5 STAR stories (2 minutes)
- [ ] Arrive 15 minutes early (or join video call 5 minutes early)
- [ ] Bring: resume (2 copies), notepad, pen, water

### During the Interview

- [ ] First 30 seconds: smile, firm handshake (or calm "hello" on video), deliver pitch
- [ ] Always ask clarifying questions before coding or designing
- [ ] Think out loud — interviewers want to see your process, not just the answer
- [ ] State time/space complexity immediately after solving, unprompted
- [ ] If stuck, say "Let me think about this for 30 seconds" — silence is fine
- [ ] End by asking 2 questions: "What does success look like in this role?" and "What is the biggest challenge your team is facing?"

### After the Interview

- [ ] Send thank-you email within 24 hours, referencing one specific topic from the conversation
- [ ] Log the interview in `interview-tracker.md` (result, feedback, what went well, what to improve)
- [ ] If rejected: ask for feedback (most companies will share high-level notes)
- [ ] If moved forward: confirm next round details and timeline in writing

---

## Salary Negotiation

### When to Negotiate

- Always. The first offer is never the best offer.
- After receiving a written offer, before signing.
- If you have competing offers, share that (tactfully).

### Negotiation Scripts

**Initial Counter:**
```
Thank you for the offer! I'm very excited about joining [Company]. Based on
my research of market rates for this role and the value I bring with [specific
skill/project], I was hoping for a package closer to [X LPA]. Would it be
possible to match that?
```

**With Competing Offers:**
```
I appreciate the offer from [Company]. I also have an offer from [Other Company]
at [X LPA]. [Company] is my top choice because [genuine reason]. Would you be
able to match or come close to that package?
```

**Signing Bonus Ask:**
```
I understand the base salary is at the band maximum. Would it be possible to
include a signing bonus of [1-2L] to bridge the gap with my other offer?
```

### Negotiation Numbers by Tier

| Scenario | First Offer | Counter | Final Expected |
|----------|------------|---------|----------------|
| Service company | 5-8 LPA | 8-10 LPA | 7-9 LPA |
| Startup | 10-15 LPA | 15-18 LPA | 12-16 LPA |
| Unicorn | 15-25 LPA | 25-30 LPA | 18-28 LPA |
| AI-First | 15-25 LPA | 25-35 LPA | 20-30 LPA |
| FAANG | 20-35 LPA | 35-45 LPA | 25-40 LPA |

---

## Common Mistakes to Avoid

1. Starting with FAANG applications before DSA fundamentals are solid
2. Applying to 500 companies with the same resume — tailor keywords per JD
3. Not tracking applications — you cannot optimize what you do not measure
4. Ignoring SQL — service companies test it heavily
5. Spending 3 months on coursework before sending a single application
6. Skipping mock interviews — practice with peers from Week 24 onward
7. Not negotiating salary — the first offer has 10-20% headroom typically
8. Studying alone — find 3-5 peers for accountability and mocks
9. Ignoring behavioral prep — STAR stories are easy to prepare and high-impact
10. Giving up after rejections — expect 80% rejection rate, it is normal

---

## FAQ

**Q: How many hours per day do I need?**
A: 8-10 hours on weekdays, 4-6 hours on weekends. Consistency matters more than intensity. Two focused hours beat five distracted ones.

**Q: Should I quit my job to prepare?**
A: Only if you have 6+ months of savings. Otherwise, prepare alongside work — use mornings for DSA, evenings for ML. Weekend sprints for projects.

**Q: What if I fail an interview?**
A: Log it in the tracker. Note what went wrong. Study that specific area. Schedule a mock focusing on that weakness. Apply to 3 more companies the same week.

**Q: How do I handle gaps in my resume?**
A: Be honest. Frame gap as "self-directed AI engineering study, built 4 production projects, completed 300+ DSA problems." Employers respect initiative.

**Q: When should I stop applying and focus on current interviews?**
A: Never fully stop. Keep sending 5-10 applications per week even during active interviews. Having options is your best negotiating leverage.

**Q: Service company or no job?**
A: Take the service company. Any income is better than no income. You can always jump to a product company in 12-18 months with experience on your resume.

**Q: How do I prepare for HR rounds?**
A: Research common HR questions (Why this company? Strengths/weaknesses? Expected salary? Notice period?). Prepare honest, specific answers. The 90-second pitch covers "tell me about yourself."

---

**START NOW: Open `00-core-cs/README.md` and begin Module 00.**
