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

### Applied AI / LLM Engineer

| Category | Before (weak) | After (strong) |
|----------|--------------|----------------|
| Fine-tuning | Fine-tuned a model | Fine-tuned Llama-2-7B with LoRA (rank 8) on 10K domain Q&A pairs, improving domain accuracy from 68% to 82% on held-out eval set, cost under $2 on spot A100 |
| Evaluation | Evaluated my RAG app | Built automated eval harness with 50 QA pairs scoring faithfulness 4.6/5 and recall@3 0.82 via LLM-as-judge, catching regressions within 1 hour of any change |
| Agent | Built an agent | Built multi-step customer-support agent with ReAct loop + tool use (search, order lookup, cancellation), resolving 85% of complex tickets end-to-end, cutting human handoff 40% |
| Serving | Deployed the model | Deployed quantized 7B model with vLLM + continuous batching serving 200 req/s at p99 1.2s on 2x A10G, autoscaling to zero at night |
| Vector search | Added vector search | Implemented hybrid BM25+dense retrieval with HNSW index in Qdrant, improving recall@3 from 0.71 to 0.82 over dense-only baseline |

### Insights from the Before/After Pairs

- Every "after" has a **metric with a number**: accuracy %, latency ms, recall@k, cost, uptime.
- Every "after" names the **technique**: LoRA, hybrid BM25+dense, cross-encoder, vLLM batching, INT8 quantization.
- Every "after" implies **you understand the WHY**, not just the what. Interviewers probe the technique.
- The "before" examples are what 90% of candidates submit. Being specific is your differentiator.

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

## Metrics Extraction — Where to Find Numbers You Do Not Remember

Not everyone has production metrics handy. Here is how to build credible numbers from what you did:

| You actually did... | Extract a number like... |
|---------------------|--------------------------|
| Processed data for a project | "processed 50K sample records / 2GB dataset" |
| API endpoints | "built 15 REST endpoints" |
| Wrote tests | "200 unit tests, 92% coverage" |
| Ran a hackathon team | "led a 4-person team to top-10 among 200 teams" |
| Cleaned data | "reduced missing-value rate from 18% to 2% via imputation" |
| Tuned hyperparameters | "improved F1 from 0.62 to 0.74 via 50-run grid search" |
| Deployed an app | "deployed to AWS, 99.9% uptime over 30 days" |
| Had an internship | "built 3 features shipped to X internal users weekly" |
| Did a class project | "implemented transformer from scratch in 400 LoC, matched reference accuracy" |
| Worked on a thesis | "analyzed N records, validated hypothesis with p < 0.05" |

**Rule:** If you cannot recover a real number, estimate a conservative floor and say "approximately". Never fabricate a specific false stat that a background check could catch — but honest, defensible estimates are expected.

**Where to look:** project READMEs, commit messages, Kaggle notebook logs, old chat messages, college assignment briefs, email threads. Recover the number and write it down permanently.

---

## Tackling Gaps and No-Experience Situations

### The 3-truth approach to gap defense

When asked about a gap, never lie but never make the interviewer dig. Lead with value:

```
"I spent [months] focused on self-directed AI engineering upskilling.
I completed 300+ DSA problems across 18 patterns, built 4 production-grade
projects including a RAG search serving 10K docs (live demo at [link]),
and ran 8 timed mock interviews. I am fully interview-ready now."
```

### For no professional experience (fresh graduate / career switcher)

Rename `Experience` to `Relevant Experience` and include:

1. **Capstone / final-year projects** — same bullet formula, with numbers.
2. **Hackathon projects** — "built X in 36 hours using Y, placed top-10".
3. **Open source contributions** — "merged 3 PRs to Z project" (verifiable).
4. **Teaching / tutoring** — "conducted Y sessions teaching J, rated 4.8/5".
5. **Freelance / fiverr** — "delivered 5 client dashboards, earning [amount]" (legitimate).

Each still follows: Action verb + How + Number.

### Frame, do not hide

| Weakness | Reframe as strength |
|----------|--------------------|
| No work experience | "4 self-built production projects with live deployments" |
| Gap in employment | "focused full-time self-study, X problems, Y projects" |
| Career switch | "combined prior [domain] knowledge with ML — rare intersection" |
| Low CGPA | omit it, lead with projects and skills |
| No FAANG | "startup where I owned the full lifecycle end-to-end" |

---

## Keyword Optimization (for ATS and the human reader)

### How ATS works

The Applicant Tracking System scans your resume for keywords from the job description. If missing, a human may never see it. Match the JD verbatim.

### Keyword extraction process

1. Read the JD, circle every concrete tech term (Python, PyTorch, RAG, Docker, Kubernetes, FastAPI, SQL, CI/CD, AWS).
2. Rewrite your resume using the EXACT term the JD uses. If the JD says "RAG pipelines", write "RAG pipelines", not "retrieval systems".
3. Put the most important keywords in section headers and the first bullet of each project (highest weight zones).

### Common role keyword sets

| Role | Priority Keywords |
|------|-------------------|
| ML Engineer | PyTorch, feature engineering, model serving, MLOps, evaluation, Docker, AWS |
| AI Engineer | LLMs, RAG, prompt engineering, embeddings, vector DBs, LangChain, eval |
| Data Scientist | SQL, A/B testing, statistical analysis, Python, pandas, visualization |
| Applied AI | FastAPI, deployment, APIs, LLM apps, RAG, CI/CD, production |

### Keyword density rules

- Every one of your top 12 skills must appear in at least one bullet (not just the Skills list).
- Do not stuff keywords — 1-2 natural uses per bullet max.
- Spell out acronyms the first time: "Machine Learning (ML)".

---

## Proofreading Pass (the 10-point final check)

Run this before every submission:

1. Read top to bottom slowly — catch typos, inconsistent spacing, dangling bullets.
2. Reverse read (bottom to top) — catches errors your brain skips when reading normally.
3. Check every verb: consistent tense (past for past work, present for current).
4. Check every number: are the metrics consistent with your story?
5. Check alignment: one-column layout, uniform margins, no weird line breaks.
6. Check filename: `FirstName-Role.pdf` (e.g. `Raushan-AI-Engineer.pdf`).
7. Open the PDF in a viewer — ensure ATS-parsable layout (no text in images).
8. Run a spell-check tool; then read aloud for flow.
9. Verify LinkedIn URLs, GitHub URLs, and project demo links load.
10. Save a versioned copy (resume_v2.pdf) before the next edit round.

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

---

## Full Example 1 — AI Engineer (Before and After)

### BEFORE (weak — common pattern)

```
SUMMARY: AI engineer with Python, ML, and LLM experience.

SKILLS: Python, ML, Deep Learning, LLMs, RAG, Docker, SQL, PyTorch

EXPERIENCE
[Company] — AI Engineer
- Built ML models for various projects
- Worked on a RAG system
- Deployed machine learning models to production
- Improved model performance

PROJECTS
1. Document chat bot using RAG
2. Customer support agent
```

**Why this fails:** No numbers. No techniques named. Vague "worked on". A recruiter
cannot tell what you actually did or how well. ATS finds few JD keywords.

### AFTER (strong — same candidate, rewritten)

```
SUMMARY: AI engineer specializing in LLM applications and production RAG.
Built and deployed 3 production systems (RAG search, support bot, fraud
scoring). Strong in retrieval, evaluation, and serving.

SKILLS (top 12): Python, PyTorch, FastAPI, LLMs, RAG, LangChain, Qdrant,
Docker, Kubernetes, SQL, Hugging Face, AWS

EXPERIENCE
[Company] — AI Engineer
- Built production RAG search over 10K legal docs: sentence-window chunking,
  bge-m3 embeddings, hybrid BM25+dense retrieval in Qdrant, cross-encoder
  reranker — recall@3 0.82, faithfulness 4.6/5
- Fine-tuned Llama-2-7B with LoRA (rank 8) on 10K domain Q&A pairs, raising
  domain accuracy from 68% to 82% on held-out eval, cost under $2 (spot A100)
- Deployed quantized 7B model with vLLM + continuous batching, serving 200
  req/s at p99 1.2s on 2x A10G, autoscaling to zero at night

PROJECTS
1. AI Document Chat (RAG) — full spec in gap-closure/production-rag-spec.md;
   live at [URL]; eval harness scores faithfulness 4.6/5 on 50 QA pairs
2. AI Customer Support Agent — ReAct loop + tool use, 85% end-to-end
   resolution, 40% reduction in human handoff
3. Production Agentic AI System — multi-agent orchestration with LangGraph,
   memory and planning, deployed with CI/CD + observability

EDUCATION
B.Tech Computer Science — [University] (2025), CGPA 8.2
```

**What changed:** every bullet now has a number and names the technique. The
summary is 2 lines with concrete outcomes. Projects are specific and live-linkable.

---

## Full Example 2 — Fresher Data Scientist (Before and After)

### BEFORE

```
SUMMARY: Recent graduate passionate about data science.

EDUCATION
B.Tech — [University] (2025), CGPA 7.8

SKILLS: Python, SQL, Data Science, Machine Learning, Statistics

PROJECTS
1. Churn prediction using machine learning
2. Sales analysis dashboard
3. Movie recommendation system
```

### AFTER

```
SUMMARY: Recent B.Tech graduate skilled in Python, SQL, and machine learning.
Built 3 data projects with measurable impact: shipped churn model, analytics
dashboard used by 30 people, recommendation system improving click-through.

SKILLS (top 12): Python, SQL, pandas, scikit-learn, PyTorch, Machine Learning,
A/B testing, Statistics, Visualization, FastAPI, Docker

PROJECTS
1. Churn Prediction — built XGBoost model on 5M-user dataset (25 features),
   recall@10% = 62%; engineered usage-decline feature improving recall 8%;
   SHAP explanations per prediction for retention team outreach
2. Sales Analytics Dashboard — built real-time dashboard tracking 8 KPIs,
   used by 30 team members daily; optimized 15 slow SQL queries reducing
   report time from 12min to 2min
3. Movie Recommendation — collaborative filtering + content-based hybrid
   (SVD + item embeddings), 15% lift in click-through in offline eval,
   served as FastAPI + Docker

EXPERIENCE
[Hackathon/Internship] — Data Analyst Intern
- Cleaned and imputed 2GB sales dataset (missing rate 18% to 2%)
- Ran 2 A/B tests; one showed 15% CTR lift with p < 0.05
- Presented findings to 5 stakeholders weekly

EDUCATION
B.Tech Computer Science — [University] (2025), CGPA 7.8
Relevant coursework: ML, Statistics, Databases
```

**What changed:** the fresher now has project bullets with numbers, techniques, and
tools. The internship (even short) is included with real deliverables. Skills map to JDs.
