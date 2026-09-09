# Resume Content Guide — Build a Shortlist-able Resume

> Resume is the gate BEFORE the interview. Service companies filter on aptitude + ATS keywords.
> Product/startup teams read the PROJECT section for 30 seconds. This guide gives you the formula,
> bullet templates for every job type, before/after examples, and the ATS rules.

---

## The 3 Rules That Beat 90% of Resumes

1. **Every bullet has a number.** "Built RAG search" is a sentence, not a bullet. "Built RAG
   search serving 5k docs at p99 1.4s, recall@3 0.82" is a bullet.
2. **Order: Experience, Projects, Skills, Education.** Education FIRST only for campus/fresher
   programs where it is the main filter.
3. **Match the JD.** Different keywords per application. Keep one master resume, export variants
   per target role (ML Engineer vs AI Engineer vs Data Scientist).

---

## Bullet Formula (memorize this)

Every bullet follows: **Action Verb** + **What** + **How** + **Number/Result**

```
[Built/Designed/Optimized/Led/Deployed] + [the thing] + [using specific tech/method] +
[result with a number]
```

The number is mandatory. If you do not have a real number, estimate conservatively and
say "approximately" — but always include one.

---

## Bullet Templates by Job Type

### ML Engineer

| Category | Before (weak) | After (strong) |
|----------|--------------|----------------|
| Model training | Trained a fraud detection model | Trained XGBoost fraud detector on 10M transactions (0.1% positive rate), achieving PR-AUC 0.58, catching 94% of fraud at 0.3% false positive rate |
| Serving | Deployed model to production | Deployed model as Dockerized FastAPI service with vLLM backend, serving 1K req/s at p99 45ms on 2x A10G GPUs |
| Pipeline | Built ML pipeline | Built end-to-end ML pipeline: Kafka streaming features, Redis feature store, batch inference, monitoring — reduced prediction latency from 500ms to 12ms |
| Evaluation | Evaluated model performance | Designed eval harness with 50 QA pairs, measuring faithfulness 4.3/5 and recall@5 0.82, automated via LLM-as-judge |
| Optimization | Made model faster | Quantized model from FP32 to INT8, reducing inference cost 4x (from $12/day to $3/day) with < 1% accuracy loss |

### AI Engineer

| Category | Before (weak) | After (strong) |
|----------|--------------|----------------|
| RAG system | Built a RAG system | Built production RAG over 10K legal docs: bge-m3 embeddings, hybrid BM25+dense retrieval, cross-encoder reranker — recall@3 0.82, faithfulness 4.6/5 |
| LLM app | Used OpenAI API | Built LLM support bot handling 10K conversations/day: prompt injection defense, citation verification, escalation routing — reduced human agent load 40% |
| Agent | Built an AI agent | Built multi-step agent with tool-use: planner (ReAct loop), code executor, web searcher — completed 85% of complex tasks end-to-end |
| Eval | Tested the model | Designed evaluation framework: 200 QA pairs, automated faithfulness scoring, regression detection — catches quality drops within 1 hour |
| Deployment | Deployed to cloud | Deployed RAG service to Fly.io with auto-scaling, CI/CD via GitHub Actions, p99 1.4s, 99.5% uptime over 30 days |

### Data Scientist

| Category | Before (weak) | After (strong) |
|----------|--------------|----------------|
| Analysis | Analyzed customer data | Analyzed 500K customer transactions, identified churn predictors (login frequency, support tickets) — built model predicting 60% of churners in top 10% |
| SQL | Wrote SQL queries | Optimized 15 slow SQL queries reducing average report generation time from 12min to 2min, saving 20 engineering hours/week |
| Dashboard | Built dashboards | Built real-time analytics dashboard tracking 8 KPIs, used by 30 team members daily for decision-making |
| A/B test | Ran A/B tests | Designed and analyzed A/B test for new recommendation algorithm: 15% increase in click-through rate, p-value < 0.01, 2-week experiment |

### Full-Stack / Backend (for placement companies)

| Category | Before (weak) | After (strong) |
|----------|--------------|----------------|
| API | Built REST API | Built RESTful CRUD API with FastAPI: 15 endpoints, JWT auth, rate limiting, 99.9% uptime, handling 500 req/s |
| Database | Used PostgreSQL | Designed PostgreSQL schema with proper indexing, reducing query time from 800ms to 45ms; implemented read replicas for 10x read scaling |
| Deployment | Deployed app | Deployed Dockerized app to AWS ECS with CI/CD pipeline, zero-downtime deployments, CloudWatch monitoring |
| Testing | Wrote tests | Wrote 200 unit tests + 30 integration tests, achieving 92% code coverage, catching 15 bugs pre-production |

---

## Section-by-Section Formulas

### Header
Name, phone, email, GitHub, LinkedIn, (optional) personal site, city. One line, clean, no photo.
Keep GitHub/LinkedIn URLs consistent with resume name.

### Summary (2 lines max — fresher can skip)
```
"AWS-certified ML engineer, 3 deployed ML products: RAG search, fraud scoring,
churn prediction. Specialize in LLM apps: retrieval, eval, serving."
```

### Skills — a 3-column table wins ATS
- Languages: Python, SQL, JavaScript
- ML/DL: scikit-learn, PyTorch, Hugging Face, LangGraph
- LLM stack: OpenAI API, Qdrant, RAGAS, vLLM
- MLOps/Cloud: Docker, Kubernetes, GitHub Actions, AWS (S3, EC2)
- Never list 25 skills; top 12, and every one must appear in a bullet somewhere.

### Projects (the money section — 3 projects max, 3-4 bullets each)

**RAG Capstone Example:**
- Built production RAG search over 10K legal docs: sentence-window chunking (300-500 tokens,
  overlap 10%), bge-m3 embeddings, HNSW index in Qdrant
- Hybrid retrieval: BM25 + dense, reciprocal rank fusion, cross-encoder rerank — recall@3
  0.71 to 0.82 vs dense-only
- Grounded answering with citation checks; LLM-as-judge eval (30 QA pairs, 0-5 rubric):
  faithfulness 4.6/5, hallucination rate < 5%
- Deployed as Dockerized FastAPI with CI (pytest + lint), p99 1.4s on free-tier host, demo: URL

**Fraud Detection Example:**
- Built real-time fraud detection pipeline: Kafka streaming (100K TPS), Flink feature
  computation, XGBoost model with PR-AUC 0.58
- Cost-sensitive training on 0.1% positive rate; threshold tuned to minimize expected loss:
  caught 94% of fraud at 0.3% false positive rate
- Feature store (Redis) with < 5ms lookup; model inference < 5ms per transaction
- Monitoring dashboard tracking drift, false positive rate by segment, model staleness

**Churn Prediction Example:**
- Built churn prediction platform for 5M users: 30-day prediction horizon, XGBoost on 25
  features, recall@10% = 62%
- Features: login frequency, feature usage trends, support tickets, billing history —
  engineered decline rate feature improved recall 8%
- SHAP explanations for each prediction, enabling retention team to personalize outreach
- Deployed as nightly batch job: feature computation (2h), scoring (30min), CRM integration

### Experience — even internships count
Same formula: action verb + how + number. "Optimized SQL queries reducing report time 62%."
If no work experience, rename section "Relevant Experience" and use academic/lab projects
and hackathons with the same discipline.

### Education
Degree, college, year, CGPA (if >= 7.5), relevant coursework line (only if space).

---

## The Story You Must Be Able to Tell

For EVERY bullet on the resume, be ready to answer:
- "Walk me through that bullet." (30-sec version: problem, approach, result, numbers)
- "What did you personally do vs the team?" (own it: specific component names)
- "What would you do differently?" (honest tradeoff + improvement)
- "What was the hardest part?" (specific technical challenge)

If you cannot tell the story of a bullet, delete the bullet.

---

## The ATS Cheat-Sheet

- Save as PDF (not docx unless asked); file name: `Raushan-ML-Engineer.pdf`
- One column layout (two-column resumes break ATS parsers)
- Standard section headers only: Experience, Projects, Skills, Education, Certifications
- Spell out first use: "Machine Learning (ML)" — parser + human both happy
- Keywords from the JD appear VERBATIM (if JD says "RAG pipelines", write "RAG pipelines")
- No images, graphs, icons, tables for core sections; no emoji
- One page for fresher/1-2 years; two max after
- No fabricated dates or companies — background checks are real
- PDF format preserves layout across all ATS systems

---

## Portfolio Adds (Day 20)

- GitHub: pin the RAG project, README first screen shows architecture + eval table + demo link
- One 2-minute Loom/YouTube demo embedded in the README
- LinkedIn: "Open to work", featured section with the project + one short post
  ("I built RAG search over X — here are 3 things I learned") — referral bait
- Personal site (optional): one page, 3 projects, no over-engineering

---

## Apply Flow (Days 20-30)

1. 5 applications/day is plenty if targeted; 10/day spray kills quality.
2. Cover letter = 4 lines: why this role, your strongest relevant number, one line on the company's product.
3. Referrals > cold applications: 3x response rate. Ask on LinkedIn for a 10-minute chat first.
4. Track applications in a sheet: company, role, date, link, status, next action.
5. Response in 48h of an interview: thank-you email with one specific topic from the conversation.

---

## Resume Quality Checklist

- [ ] Every bullet has at least one number
- [ ] Top 12 skills all appear in at least one bullet
- [ ] JD keywords appear verbatim in the resume
- [ ] One-column, PDF, standard section headers
- [ ] No more than 3 projects, 3-4 bullets each
- [ ] Each bullet tells a story you can explain in 30 seconds
- [ ] File name: Firstname-Role.pdf
- [ ] Under 2 pages (1 page for fresher)

## Master Resume Checklist

- [ ] Master resume draft (Day 1)
- [ ] 3 project bullets with numbers (Day 3)
- [ ] ATS-verified PDF export (Day 7)
- [ ] Resume v2 — 2 pages max, no fluff (Day 20)
- [ ] GitHub pinned + demo video (Day 23)
- [ ] LinkedIn featured + open-to-work (Day 20)
- [ ] Application tracker sheet created (Day 20)
- [ ] 15 applications sent (Day 30)
- [ ] 5 referral chats requested (Day 28)
