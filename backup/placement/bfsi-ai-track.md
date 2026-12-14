# BFSI × AI/ML track — revised recommendation

**Written 19 Nov 2026. This supersedes the Java-first plan in
`banking-tech-transition.md` as the *primary* track.**
That file stays valid as Track B (fallback), and its banking-domain reading
list, interview discipline and kill criteria all still apply here.

---

## 1. The answer: yes — and it's a better fit than the Java plan

You asked whether you can join as "financial knowledge + AI/ML + Python". You can,
and after seeing the whole picture I'm revising my own recommendation.

I built the Java bank-tech plan around **"which door has the most open seats"**.
C-Edge has 15 Java seats today. That's a real signal — but it optimises for
*openings*, not for *you*.

Compare honestly:

| | **Track B — Java bank-tech** | **Track A — BFSI AI/ML (Python)** |
|---|---|---|
| Language switch | 6 weeks (Java + Spring) | **none — Python is already yours** |
| Gap to close | Java, Spring, Oracle SQL | banking domain (~40 hrs) + classical ML (~4 wks) |
| Your existing evidence | ~20% relevant | **~70% relevant** |
| Open seats today | many | fewer, but growing fast |
| Competition | every Java dev in India | fewer, and most lack the banking half |
| Pay at 3 yrs | ₹10–16L | **₹14–25L** (market range) |
| Ceiling at 8 yrs | ₹25–40L | **₹40–70L** |
| Credential gate | none | some — see §5 |

You already have: FastAPI services in production, RAG with citations, a retrieval
evaluator with Recall@4 0.93 / MRR 0.89, a state machine that cut cost 37×, 35
tests, and a WhatsApp AI support system live at a real company. **That is not a
beginner AI portfolio.** Rebuilding it in Java would be hiding your best asset.

**Track A is the primary track. Track B is the fallback if Track A produces no
interviews by week 14.**

## 2. What the role actually is — three different jobs

"Financial knowledge + AI/ML" is not one job. It's three, with different gates.

| Sub-track | What you do | Gates | Fit for you |
|---|---|---|---|
| **A1 — GenAI / AI Engineer (BFSI)** | Build LLM features: support automation, document Q&A, extraction, agent workflows, guardrails, evals | Engineering + LLM systems. **No finance degree.** | **Best — 80% there** |
| **A2 — Data Scientist / ML Engineer (credit, fraud, AML)** | Build and evaluate models: credit scoring, fraud detection, churn, collections propensity | Statistics, sklearn, feature engineering, often a quant degree | Good — needs 4–6 weeks of ML fundamentals |
| **A3 — Model Risk / Validation** | Independently validate other people's models, write validation reports, model governance | Quant degree **or** FRM/CFA, plus real statistics | **Not yet** — 1–2 years away |

**Target A1 as the job title. Add A2 skills so you can answer "have you built a
model?" honestly. Ignore A3 until you have 5 years.**

## 3. The uncomfortable truth about "AI/ML" in banking

Bank job descriptions saying *AI/ML* mostly mean **classical ML** — logistic
regression, gradient boosting, feature engineering, precision/recall trade-offs —
not LLM APIs. Fraud detection, credit scoring and AML are gradient-boosted trees,
not chatbots.

If you only ever ship LLM features, you will lose to candidates who can discuss
ROC-AUC, class imbalance and threshold selection at a given cost ratio.

So Track A is **two skills, not one**:

```
BFSI AI Engineer = banking domain  +  classical ML  +  LLM systems engineering
                    (reading)         (4-6 weeks)     (already strong)
```

That combination is genuinely rare. Plenty of people have one. Very few have all
three, and the ones who do are who banks are paying for.

## 4. Why now — the market signal

SBI's own adverts are the proof of where banks are spending:

- **SCO/2026-27/30** (Oct–Nov 2026, closed 16 Nov): **GM & Chief AI Officer, CTC ceiling ₹1.6 crore.** Three DGMs at ₹1.2 cr (Risk & Operational Analytics; AI Governance & Compliance; Data Engineering, Model Application Development & AI Ops). Two AI architects at ₹90 lakh.
- **SCO/2025-26/16**: Manager & Deputy Manager — **Risk Specialist (Model Risk Management)** — a dedicated model-validation function, at bank scale.
- **SCO/2026-27/11**: **Deputy Manager (AI Specialists)** — the mid-level entry point, interviews held Nov 2026.

Banks are not experimenting with AI any more. They are building permanent
organisations, with governance and model risk functions attached. That means
**mid-level hiring will follow the leadership hiring** — exactly the window you'd
be entering in 2027.

## 5. Credentials — the honest position

| Claim | Reality |
|---|---|
| "You need a data science degree" | For A1 (GenAI engineering): **no.** For A2 at large GCCs and analytics firms: often yes, or "B.Tech + demonstrable skill". For A3: effectively yes |
| "You need FRM/CFA" | Only for risk/quant tracks (A3). Not for AI engineering |
| "Buy a certification" | **Don't.** No BFSI hiring manager has ever hired an AI engineer because of a certificate. Verify before spending a rupee |
| "MBA Finance helps" | Helps for product/business roles, not engineering. Skip it now |

**Your credential substitute is a deployed BFSI system with numbers.** That's what
you already know how to produce.

Check one thing in week 1: your degree. If it's a 4-year B.E./B.Tech (any branch)
or MCA/M.Sc, most A1 postings are open to you. Several A2 postings will accept
"any engineering + strong portfolio"; the rest won't, and you don't need them.

## 6. The 20-week plan

Today is **Thu 19 Nov 2026**. Week 1 is this week. 12–16 hrs/week, alongside your
current job — no income gap.

| Phase | Weeks | Dates | Focus | Milestone |
|---|---|---|---|---|
| **1 — Domain** | 1–4 | 19 Nov – 16 Dec | Banking literacy + BFSI data vocabulary | Can explain 25 banking terms cold (§10) |
| **2 — Classical ML** | 5–9 | 17 Dec – 20 Jan | Statistics, sklearn, evaluation, imbalance | A fraud/credit model with a cost-based threshold report |
| **3 — BFSI LLM systems** | 10–14 | 21 Jan – 24 Feb | Evals, RAG over policy docs, guardrails, structured output, cost | A document-intelligence service deployed |
| **4 — Apply + interview** | 12–20 (parallel) | 4 Feb – 8 Apr | 5 applications/week, 1 mock/week | **3 interview loops, 1 offer** |

**Expected offer: Mar–Apr 2027.** Applications start week 12, in parallel with
Phase 3 — never after it.

### Phase 1 — banking literacy (weeks 1–4)

| Week | Subject | Source (all free) |
|---|---|---|
| 1 | How a bank earns: CASA, NIM, loan book, fee income. GL structure, double-entry, posting | SBI/HDFC annual report — "Notes to Accounts" |
| 2 | Payment rails: NEFT, RTGS, IMPS, UPI, AEPS, NACH, BBPS. Clearing vs settlement. NPCI's role | `npci.org.in/what-we-do` |
| 3 | **Credit**: CIBIL score bands, DPD, NPA classification, provisioning, EMI/amortisation, LTV, FOIR | RBI Master Directions on loans & advances |
| 4 | **Risk & compliance**: KYC/CKYCR, AML typologies, fraud types (ATO, mule, phishing, chargeback), why model governance exists | RBI KYC Master Direction; any bank's "Basel III disclosures" section |

Deliverable: a one-page glossary in your own words. If you can't define a term
without a reference, you don't own it yet.

### Phase 2 — classical ML, the real gap (weeks 5–9)

| Week | Topic | Build |
|---|---|---|
| 5 | Statistics: distributions, sampling, hypothesis tests, correlation vs causation, confidence intervals | Notebook: explore a real transaction dataset |
| 6 | Supervised learning: logistic regression, trees, gradient boosting. Bias/variance, regularisation | Credit default classifier on a public dataset |
| 7 | **Evaluation**: ROC-AUC vs PR-AUC, precision/recall, confusion matrix, **cost-based threshold selection**, cross-validation, leakage | Threshold report: "at ₹X per false positive and ₹Y per false negative, choosing T=… minimises loss" |
| 8 | Class imbalance, feature engineering, SHAP-style explainability, model cards | Add explanations + model card to the classifier |
| 9 | Unsupervised: clustering, isolation forest, anomaly detection for fraud; drift basics | Fraud anomaly detector with a precision-at-fixed-recall report |

**The week-7 deliverable is the one that makes you sound senior.** "I chose the
threshold by expected cost, not by maximising accuracy" is a sentence most 3-year
candidates cannot say.

### Phase 3 — BFSI LLM systems (weeks 10–14)

You already know most of this. The work is making it *banking-grade*:

| Week | Work |
|---|---|
| 10 | Evals as a first-class artefact: a golden set, retrieval metrics, answer faithfulness, regression tests in CI |
| 11 | RAG over **regulatory documents** (RBI master directions, loan policy PDFs) with **citations and refusal behaviour** — never answer without a source |
| 12 | Guardrails **in code, not prompts**: PII redaction, allow-lists, schema-validated outputs, deterministic calculators for every number |
| 13 | Cost and latency engineering: caching, batching, model routing, a ₹-per-1000-requests report |
| 14 | Deploy: Docker, VPS, HTTPS, observability, a public demo URL |

## 7. Three projects — the BFSI AI portfolio

| # | Project | Why it wins | Stack |
|---|---|---|---|
| **1** | **Banking policy assistant** — RAG over RBI master directions + a bank's loan policy, answers with clause-level citations, refuses when unsupported, 30-question golden set, CI eval | Every bank and bank-tech vendor is building exactly this. Your existing RAG + evaluation discipline makes it 2 weeks, not 2 months | Python, FastAPI, a vector store, pytest |
| **2** | **Credit decisioning model + explainability** — default classifier, cost-based threshold, model card, fairness slices by segment | Proves you can do A2, not just LLM wrappers. Answers "have you built a model?" with evidence | pandas, scikit-learn/lightgbm, matplotlib |
| **3** | **Statement → structured data extractor with deterministic maths** — LLM extracts, **pure Python** computes income/FOIR/obligations, mismatches flagged | Shows the principle banks actually demand: LLMs interpret, code computes, nothing financial is left to a sampling model | FastAPI, pydantic, pytest, LLM API |

Project 3 is the discriminating one. Most "AI in banking" demos let the LLM do
arithmetic — which is exactly what a risk officer will reject. Yours doesn't.

## 8. Where to apply — titles and employers

**Search these exact titles** (not "AI/ML" alone):

`GenAI Engineer` · `AI Engineer BFSI` · `LLM Engineer` · `Data Scientist – Banking` ·
`ML Engineer – Fraud` · `Credit Risk Analyst` · `Risk Analytics` · `AI Product Engineer` ·
`Applied AI Engineer` · `Document AI`

| Tier | Employers |
|---|---|
| **Banks' own AI/tech teams** | SBI (Innovation Centre, AI org), HDFC, ICICI, Axis, Kotak, IDFC First, Federal |
| **GCCs of global banks** | JPMorgan, Citi, Wells Fargo, HSBC, Standard Chartered, Barclays, Deutsche Bank, BNY — all have large India AI/analytics centres |
| **Bank-tech vendors** | C-Edge, Infosys Finacle, TCS BFSI, Mphasis, LTIMindtree, Capgemini, Cognizant |
| **BFSI analytics specialists** | Fractal, Mu Sigma, Tredence, Quantiphi, LatentView, Sigmoid, Gramener |
| **Credit bureaus & regtech** | CIBIL/TransUnion, Experian, Equifax, CRIF, Signzy, Bureau.id, Perfios |
| **Fintech / payments** | Razorpay, Cashfree, Zeta, Juspay, Setu |
| **Consulting (BFSI analytics)** | Deloitte, PwC, EY, KPMG — already in your pipeline |

**Apply direct on career pages first, portals second.** Same rule as before:
5 applications/week from week 12, logged in `placement/bank-applications.csv`.

## 9. Interview question bank — BFSI AI

**Classical ML (~30%)**
- Precision vs recall — which do you optimise for fraud, and why
- ROC-AUC vs PR-AUC on imbalanced data
- How do you pick a threshold for a credit model
- Overfitting: symptoms, causes, fixes
- Feature leakage — give a banking example
- How would you explain a rejection to a customer and to a regulator
- Model drift: how do you detect it, what do you do

**LLM systems (~30%)**
- How do you evaluate a RAG system beyond "it looks good"
- How do you stop hallucination in a regulated answer
- When should the LLM *not* compute a number
- Prompt injection and how you defend
- Cost per 1000 requests: how you'd cut it in half
- Structured output: schema enforcement and retries

**Banking domain (~25%)**
- NEFT vs RTGS vs IMPS vs UPI
- What is DPD, when does an account become NPA
- What is FOIR and why lenders care
- CIBIL score bands and what moves them
- What is model risk management and why regulators require it
- AML typologies: structuring, mule accounts, round-tripping
- KYC: what CKYCR is

**Engineering (~10%)** — FastAPI, idempotency, queues, Docker, SQL, tests

**Behavioural (~5%)** — 90-second intro (still unanswered), why banking, STAR on the ₹6.75 → ₹0.18 project and the retrieval evaluation

## 10. Twenty-five terms you must own

CASA · NIM · GL · posting · double-entry · nostro · vostro · NEFT · RTGS · IMPS ·
UPI · AEPS · NACH · clearing · settlement · NPCI · DPD · NPA · provisioning ·
FOIR · LTV · CIBIL · KYC · CKYCR · AML · mule account · chargeback ·
model risk · drift · ROC-AUC · PR-AUC · precision · recall · leakage ·
golden set · faithfulness · guardrail

## 11. Kill criteria

| Signal | Response |
|---|---|
| No interviews by week 14 (25+ applications) | CV/positioning problem. Rewrite top third, get 3 referrals, apply Tier 1 only |
| Interviews, rejected on ML depth | Extend Phase 2 by 3 weeks; add a second model project |
| Interviews, rejected on banking domain | Extend Phase 1 reading; you're under-preparing the cheapest part |
| ML phase not clicking by week 9 | Drop A2, go pure A1 (LLM engineering). Still hireable, slightly narrower |
| No offer by week 20 | Switch to **Track B (Java bank-tech)** using `banking-tech-transition.md`. The banking domain you learned is 70% shared |
| You start a different project | Stop. One track, 20 weeks |

## 12. When banking-sector tech actually hires

Two separate calendars. Know which one you're on.

### A. Non-exam routes (bank-tech vendors, core banking, payments, private banks, GCCs) — year-round

| Months | Volume | Why |
|---|---|---|
| **Apr–Jul** | **Peak** | Appraisal + bonus season; attrition peaks; backfills approved |
| Aug–Oct | High | New-FY projects funded, headcount released |
| Jan–Mar | Moderate | Budgets locked for next FY, offers resume |
| **Nov–Dec** | **Slowest** | Holidays, budget exhaustion, freeze — **walk-in drives still happen** |

Lateral tech hiring never fully closes. There is no window to wait for — which
means **the calendar is not your constraint; preparation and applications are.**

### B. PSB exam routes — fixed calendar (2026 observed → 2027 expected)

| Exam | Notification | Prelims | Mains | Interview | Joining |
|---|---|---|---|---|---|
| **IBPS CRP-SPL (IT Officer)** | Jul 2026 | Oct–Nov | Jan | Feb–Mar | mid-2027 |
| IBPS CRP-PO | 1 Jul 2026 | Oct | Nov | Jan–Feb | 2027 |
| IBPS CRP-Clerk/CSA | Jul–Aug 2026 | Aug–Sep | Oct | — | 2027 |
| SBI PO / SBI JA | Jun–Jul 2026 | Jul–Aug | Sep–Nov | Dec–Feb | 2027 |
| RBI Grade B | May–Jul | Sep | — | — | 2027 |
| **SBI SCO (IT/AI specialists)** | **4–6 batches/yr** | — | — | — | rolling |

Each SBI SCO advert is open **14–21 days**. Observed batches in 2026: Apr, Aug,
Sep, Oct–Nov.

**Consequence: for exam routes, missing June–September costs you a full year.**
For Track A (BFSI AI), missing nothing — apply whenever you're ready.

### The alignment that matters

Both plans are built to land you in the **Apr–Jul 2027 peak**:

- Part-time (16 hrs/wk) from 19 Nov → ready ~**8 Apr 2027**
- Full-time (40 hrs/wk) from 1 Dec → ready ~**22 Feb 2027**

Both hit the hiring peak. The part-time route gets there 6 weeks later and keeps
₹3 lakh of salary. That's the trade in §13.

---

## 13. The 3-month full-time variant — and why you should not quit

### Can it be done in 3 months full-time? Yes, with room to spare.

| | Hours |
|---|---|
| The 20-week part-time plan | 16 hrs/wk × 20 = **320 hrs** |
| 3 months full-time (40 hrs/wk × 12) | **480 hrs** |
| 3 months aggressive (50 hrs/wk × 12) | **600 hrs** |

So full-time gives you **1.5–1.9× the hours in 60% of the calendar time.** The work
compresses cleanly:

| Week | Dates | Full-time focus | Deliverable |
|---|---|---|---|
| 1 | 1–7 Dec | Banking domain (40 hrs) | 25-term glossary in your own words |
| 2–4 | 8–28 Dec | Statistics → supervised → evaluation → imbalance → anomaly (120 hrs) | Credit classifier + **cost-based threshold report** |
| 5–7 | 29 Dec – 18 Jan | BFSI LLM systems: evals, RAG over regulations, guardrails, cost, deploy (100 hrs) | Policy assistant live at a URL |
| 8–10 | 19 Jan – 8 Feb | Project 2 (credit model) and Project 3 (statement extractor) polished | 3 repos, 2 deployed |
| 11–12 | 9–22 Feb | Interview prep: question bank, 6 mocks, STAR stories, CV | **Interview-ready 22 Feb 2027** |
| **in parallel from week 6** | **from 12 Jan** | **5 applications/week** | **~35 applications by week 12** |

Note the dates assume a start on **1 Dec 2026**. If you keep working while studying
at 20 hrs/week instead, the same material finishes ~**8 Apr 2027** — still inside
the peak hiring window, described below.

### The maths on quitting — with your actual salary

Earlier versions of this file assumed ₹50–60k/month. At **₹13,800/month**, the
arithmetic is completely different:

| Item | At ₹13.8k/mo (actual) | At ₹55k/mo (assumed earlier) |
|---|---|---|
| Salary forgone, 5 months | **₹69,000** | ₹2.75 lakh |
| Living costs while unemployed | ₹60–80k | ₹60–80k |
| **Total outlay** | **~₹1.3–1.5 lakh** | **~₹3.4–3.6 lakh** |
| Time saved | 6–7 weeks | 6–7 weeks |

At ₹13,800 you are not protecting a good salary by staying — you are protecting
**₹69,000 over five months**. That is not a reason to delay a ₹14–18L career.

But there is a better move than quitting to study: **quit into a better job.**

### The move that beats both options

Patna has live Laravel/PHP roles at **₹4.5–8.5 LPA** (Srev Evolution, MultiForgeX,
Bit Byte Fly at ₹25–30k/mo) and agenticity at **₹50k–1L/mo** for AI Engineer. Any of
them is a **2–5× income jump within 4–6 weeks**.

So the sequence is:

1. **Now – week 4:** apply to the 5 Patna roles + agenticity. Any offer triples income.
2. **While employed there:** continue the 20 hrs/week BFSI plan, now funded properly.
3. **Month 12–18:** jump to ₹14–18L with the BFSI portfolio complete.

Quitting to study at ₹13.8k buys you 6 weeks and no income. Quitting **into** a
₹40k job buys you the same 6 weeks, plus ₹26k/month, plus an anchor reset, plus
"currently employed" on your CV — which Indian recruiters weight heavily.

**Reserve outright quitting for the case where no job lands by end of December.**
At that point the outlay is only ~₹1.4 lakh and the argument flips.

**You are paying ~₹2 lakh and an unemployment risk to save five weeks.** Even at a
perfect outcome that's a mediocre trade; if no offer lands by month 4, you're
job-hunting from unemployment, which is materially harder — recruiters discount
candidates who are out of work, and you lose negotiating leverage.

### Do this instead

Stay employed. Find **20 hrs/week** — 2 hrs each weekday evening plus 4 hrs
Saturday and 2 hrs Sunday. That's 4 months instead of 3, and it costs nothing.

### The only three conditions where quitting is correct

1. Your current job is destroying your health or your learning time is zero because of hours, **and** you have 6+ months of runway saved.
2. You already have **3+ interview loops running** and need daytime availability for them.
3. You have a signed offer with a start date, and quitting is just notice.

None of those are true today.

### If you quit anyway: the single-target version

You asked: full-time, one target, which sector?

**Answer: BFSI-focused AI engineering.** Not "BFSI" and not "AI" separately — the
intersection. The employers are the BFSI-heavy analytics firms, the Big-4 BFSI
practices, and the bank GCCs:

| Tier | Employers | Band |
|---|---|---|
| **1** | Fractal, Quantiphi, Tredence, Sigmoid, LatentView | ₹14–22L |
| **1** | Deloitte USI, EY GDS, PwC AC, KPMG — BFSI practices | ₹14–22L |
| **2** | Bank GCCs — JPMorgan, Citi, Wells Fargo, HSBC, StanChart, Barclays, Deutsche, BNY | ₹18–28L |
| **3** | CIBIL, Experian, CRIF, Signzy, Perfios | ₹14–20L |
| **4** | Fintech — Razorpay, Zeta, Cashfree, Juspay | ₹16–26L |

Why this and not the alternatives:

| Alternative | Why it loses |
|---|---|
| **Generic AI engineering** | 10× the competition, no differentiator. You become one of 5,000 "LLM + LangChain" CVs |
| **Gaming** | 30–60 openings in the whole country, same band, highest layoff volatility |
| **Pure fintech backend** | Real market, but Java/Go-heavy and you compete with 5-year payment engineers |
| **Pure BFSI domain roles** (risk, ops, credit) | You'd be a career-changer with no finance credential |
| **Pure services** (TCS/Accenture generic) | Lowest band, slowest process, worst ceiling |

The intersection wins because it's the only place where **all three of your assets
count at once**: production backend, evaluated LLM systems, and the domain
vocabulary you're learning this week. Any single one of them puts you in a crowd.
All three is a short list.

**The one thing to target:** a deployed **BFSI document-intelligence service** —
RAG over RBI master directions and a loan policy, clause-level citations, refusal
when unsupported, a 30-question golden set in CI, and a ₹-per-1000-requests report.
One URL, one README, one 3-minute demo. That artifact is the entire interview.

**Hard gate, if you quit:** week 8 of full-time = **3 live interview loops or you
start applying to anything in band**. Week 12 = accept the best offer on the table.
No extensions. A quit with no gate becomes a year.



Three months of full-time study produces a **prepared** candidate. It does not
produce a **hired** one. Hiring needs 60+ applications across 20 weeks, 3 interview
loops, and a CV that says "backend engineer who builds and measures LLM systems"
in the top third.

**Preparation is the part you can control and the part you have been planning for
five days. Applications are the part that actually converts, and the count is
zero.** Study faster if you like — but the first number that has to change is not
hours, it's applications submitted.

---

## 14. Start here — tonight, 40 minutes

1. **Write your degree and branch** in this file's §5 blank: `Degree: ______`
2. **Pick the dataset** for the week-6 credit model and save the link here: `Dataset: ______` (Kaggle "Give Me Some Credit" or the UCI German Credit dataset both work)
3. **Open SBI's annual report** ("Notes to Accounts" → advances, provisioning) and read 5 pages. Not to understand everything — to see the vocabulary.
4. **Write the first glossary line:** `CASA = ______` in your own words.

Then tomorrow: five more terms. Twenty-five terms in twenty-five days is the
cheapest investment in this entire plan.

---

## Appendix — the one sentence that explains your whole position

> "I'm a backend engineer who builds LLM systems and measures them, moving into
> BFSI — so I bring production engineering plus evaluation discipline, and I'm
> adding credit risk and model evaluation."

Say it in every interview, in that order: **engineering first, AI second, banking
as the direction.** Never lead with "I'm learning AI" — you already ship it.
