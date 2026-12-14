# Banking-sector tech transition — the full plan

**Written 19 Nov 2026.**

> **Track status (updated same day):** this is now **Track B — the fallback**.
> The primary track is **BFSI × AI/ML (Python)** in
> [`bfsi-ai-track.md`](bfsi-ai-track.md) — no language switch, ~70% of your
> existing evidence already counts, higher ceiling.
> Switch to this file if Track A produces no interviews by **week 14**.
> Everything below still applies to both tracks: the banking-domain reading
> list (§7), the SQL module (§6 week 4), the interview weighting (§4) and the
> kill criteria (§11).

Owner: Raushan Kumar — backend engineer, 3 yrs (Laravel/PHP, multi-tenant SaaS,
WhatsApp AI support, FastAPI, RAG).
Goal: employed as a **tech person inside the banking sector** — bank-tech vendor,
core-banking product company, payments company, or a private bank's own tech team.
Target: **₹12–16 LPA**, offer by **Feb–Apr 2027**, based in Patna/remote or willing
to relocate.

---

## 0. What "banking sector tech" actually means

Five employer categories. They are not interchangeable, and only three are open to
you without an exam.

| # | Category | Examples | Entry | Fit for you |
|---|---|---|---|---|
| 1 | **Bank-tech vendors** (banks are their clients) | C-Edge (TCS+SBI), TCS BFSI, Infosys, Wipro, LTIMindtree, Mphasis, Capgemini, Cognizant, HCLTech | Interview only | **Primary target** |
| 2 | **Core-banking product companies** | Finacle (Infosys), TCS BaNCS, Oracle FLEXCUBE, Intellect Design, Nucleus Software, Temenos | Interview only | **Strong secondary** |
| 3 | **Payments / rails** | NPCI, FIS, Fiserv, ACI Worldwide, Euronet, Juspay, Razorpay, Cashfree, Zeta, Perfios | Interview only | **Strong secondary** |
| 4 | **Private banks' in-house tech** | HDFC, ICICI, Axis, Kotak, IDFC First, Federal, Yes | Interview only | Good |
| 5 | **Public sector banks (IT Officer)** | SBI, BoB, Canara, Union, PNB, Indian, Central, UCO, IOB | **Written exam** | Parallel lottery ticket |

**Deliberately excluded:** branch/clerical roles (Seva Sarathi, CSA, JA). They use
no tech skill, pay ₹15–30k, and the role exists specifically to move customers off
counters — it is the automation, not a shelter from it.

## 1. The one decision this plan makes

**You will switch your primary language to Java + Spring Boot, and you will keep
PHP as a second language.**

Not because Java is better. Because **bank-tech in India runs on Java, Oracle and
PL/SQL**. Every C-Edge role, every Finacle integration, every bank middleware job
is Java. Staying PHP-only caps you at fintech startups and Patna agencies.

This is a **language switch, not a career restart**. You already know HTTP, SQL,
auth, queues, deployment, testing and multi-tenancy. What's new is syntax,
frameworks and ecosystem. That is a 6-week problem, not a 2-year one.

PHP does not disappear: it stays on the CV, it stays your fastest delivery
language, and it's how you ship Patna client work for money while you study.

## 2. Honest audit — assets, gaps, blockers

### Assets (already true, verifiable)

| Asset | Evidence |
|---|---|
| 3 yrs production backend | Givni Pvt Ltd, multi-tenant Laravel SaaS |
| Real integrations | WhatsApp Business API via n8n, third-party APIs |
| AI/LLM systems | RAG assistant with citations (FastAPI/ChromaDB) |
| Cost engineering | TeleCall AI: ₹6.75 → ₹0.18 per call, 9-state machine |
| Evaluation discipline | retrieval-lab: Recall@4 0.93, MRR 0.89, 35 tests |
| Shipping | Sampark AI: 12/12 tests, 4 live endpoints, CORS, deployed locally |

Those last three lines are genuinely rare at 3 years. Keep them prominent.

### Gaps (this plan exists to close them)

| Gap | Severity | Closed by |
|---|---|---|
| No Java / Spring Boot | **Critical** — blocks 90% of bank-tech roles | Phase 1 (weeks 1–6) |
| SQL depth (Oracle/PL-SQL, tuning) | **High** — ~30% of bank interviews | Phase 1–2, SQL module |
| No banking domain vocabulary | **High** — the actual differentiator | Phase 2 (weeks 7–12) |
| No deployed public URL | Medium | Phase 1 week 6 |
| No DSA under time pressure | Medium | 5 problems/week, all phases |
| Single-language CV | Medium | Phase 1 |
| No referrals / network in BFSI | Medium | Phase 3 |

### Blockers (cannot be fixed by study — plan around them)

| Blocker | Reality | Workaround |
|---|---|---|
| **Degree eligibility for IBPS SO** | IT Officer Scale I requires 4-yr B.E./B.Tech in CS/IT/ECE, or PG in IT, or graduate + DOEACC 'B' | **Check this in week 1.** If it fails, the IBPS route is closed permanently and category 5 shrinks to lateral SCO adverts only |
| **PSB calendar** | IBPS registration closed Jul 2026; next ~Jul 2027 | Category 5 is a 2028 outcome. Never the primary plan |
| **Age** | IBPS SO is 20–30 | Confirm you're inside it |
| **Location** | Patna has almost no bank-tech employers | Remote first; relocate for C-Edge (Mumbai/Thane/Hyderabad) if offered |
| **Notice period** | Unknown — check your Givni contract | Know the number before interviewing (30 vs 60 vs 90 days changes every start date) |

## 3. Target roles and their bars

| Role | Typical experience | Stack | Where |
|---|---|---|---|
| **Java Developer (bank-tech)** | 2–4 yrs | Core Java, Spring Boot, Hibernate, PostgreSQL/Oracle, REST | C-Edge (15 open), Mphasis, LTIMindtree |
| **Application Support Engineer** | 2–4 yrs | SQL, logs, incident triage, some Java | C-Edge, FIS, Fiserv, Euronet |
| **PL/SQL Developer** | 2–4 yrs | Oracle PL/SQL, packages, batch, tuning | C-Edge (AEPS), Intellect, Nucleus |
| **Backend Engineer (payments)** | 2–5 yrs | Java/Go/Node, high-throughput APIs, idempotency | NPCI, Juspay, Razorpay, Zeta, Perfios |
| **Integration Engineer (core banking)** | 2–5 yrs | Java, XML/ISO 20022/8583, MQ | Finacle, TCS BaNCS, Temenos partners |
| **IT Officer Scale I (PSB)** | 0–3 yrs | Exam + IT fundamentals | 11 PSBs via IBPS (2027 window) |

**Your realistic entry point: Java Developer at 2–4 yrs experience, or Application
Support as an immediate foot in the door.** Both are in band.

## 4. Interview weighting — study in this proportion

Bank-tech interviews for a 3-year dev are not DSA-heavy. This is the actual split:

| Area | Weight | Why |
|---|---|---|
| **Java + Spring Boot** | **40%** | Can you write and reason about the code they run |
| **SQL / PL-SQL / tuning** | **25%** | Every bank system is a database with an app attached |
| **Banking domain** | **20%** | Your differentiator — most Java candidates have zero |
| **DSA + system design** | **10%** | Arrays/strings/hashmaps, plus "design a transfer API" |
| **Communication / STAR** | **5%** | Explaining your work in 90 seconds |

**Do not over-invest in LeetCode.** 150 hard problems will not get you a bank job.
40 easy/medium problems plus a working Spring service will.

## 5. The 26-week schedule

Today is **Thu 19 Nov 2026**. Week 1 starts today. 12 hrs/week minimum,
18 hrs/week stretch.

| Phase | Weeks | Dates | Deliverable | Done when |
|---|---|---|---|---|
| **1 — Language switch** | 1–6 | 19 Nov – 30 Dec 2026 | Java + Spring Boot + SQL depth | Ledger API deployed at a public HTTPS URL, 30+ tests, CI green |
| **2 — Domain + projects** | 7–12 | 31 Dec – 10 Feb 2027 | Banking literacy + 2 portfolio projects | Ledger + reconciliation deployed, 60+ tests, README with diagrams |
| **3 — Apply + interview** | 7–18 (parallel) | 31 Dec – 24 Mar 2027 | Applications and interview loops | 5 applications/week from week 7; 3 loops by week 18 |
| **4 — Close** | 19–26 | 25 Mar – 19 May 2027 | Offer, negotiation, joining | Signed offer; notice served |

**Expected offer window: week 12–18 → early Feb to late Mar 2027.**
If you're not interviewing by week 12, the problem is positioning, not skill
(see §11).

### Weekly rhythm

| When | Hours | What |
|---|---|---|
| Mon–Fri evenings | 2 hrs/night = 10 | Curriculum of the current phase |
| Saturday | 4 hrs | Build — project work, no tutorials |
| Sunday | 2 hrs | Review, 5 DSA problems, 1 application batch, weekly log |
| **Total** | **16 hrs** | |

Non-negotiable: **Sunday's application batch happens even in a bad week.** Study
can slip; applying cannot.

## 6. Phase 1 — Java + Spring Boot + SQL (weeks 1–6)

### Week-by-week

| Week | Topic | Deliverable |
|---|---|---|
| **1** | Java for a PHP dev: types, generics, collections, `equals`/`hashCode`, immutability, exceptions, Maven, IDE setup | One CLI app, 20 exercises solved by hand |
| **2** | OOP, interfaces, composition; JUnit 5 + Mockito; test-first habits | `EmiCalculator` library with 20 unit tests, no framework |
| **3** | Spring Boot: REST controllers, DTOs, bean validation, `@ControllerAdvice`, profiles, logging | Running API on `localhost:8080`, 6 endpoints |
| **4** | **SQL depth (Oracle-flavoured):** joins, `GROUP BY`/`HAVING`, window functions, `MERGE`, cursors, PL/SQL blocks, indexes, `EXPLAIN`, isolation levels, deadlocks | 25 tricky queries solved on a seeded Postgres/SQLite DB |
| **5** | Persistence: JPA/Hibernate, entities, repositories, `@Transactional` pitfalls, N+1, Flyway migrations, Testcontainers | CRUD + migrations + integration tests |
| **6** | Security + deploy: Spring Security, JWT, idempotency keys, Docker, docker-compose, nginx, HTTPS on a VPS, GitHub Actions | **M1: public URL, CI green, 30+ tests** |

### M1 — the milestone that changes your CV

**"Banking Ledger API"** — deployed, public, testable:

```
POST /accounts                        create account (id, name, type)
POST /transactions                    {from, to, amount, idempotency_key}
GET  /accounts/{id}/balance           derived, never stored as truth
GET  /accounts/{id}/statement         paginated postings
POST /journals                        double-entry batch (debits == credits)
GET  /health, /metrics
```

Rules that make it look like banking rather than a tutorial:
- **Double-entry only.** Every transaction writes ≥2 postings; debits must equal credits or it's rejected.
- **Idempotency.** Same `idempotency_key` twice → same response, one effect.
- **Balance is derived** from postings, never a mutable column.
- **Money is integer paise**, never floats.
- **All amounts and posting rules are pure functions with unit tests.**

A candidate who says *"balance is derived from an immutable posting log, and the
transfer endpoint is idempotent on a client-supplied key"* is speaking the
language of every payments team in India.

## 7. Phase 2 — banking domain + the two projects worth showing (weeks 7–12)

### Banking literacy, in this order (≈40 hrs total)

| Week | Subject | Source |
|---|---|---|
| 7 | How a bank makes money: CASA, loan book, NIM, GL structure, double-entry in banking, nostro/vostro, why reconciliation exists | RBI "Trends and Progress of Banking in India"; any bank annual report (SBI's is free) |
| 8 | India's payment rails: NEFT, RTGS, IMPS, UPI, AEPS, NACH, BBPS — clearing vs settlement, NPCI's role, ISO 8583 vs ISO 20022 | NPCI product pages (`npci.org.in/what-we-do`); RBI payment system docs |
| 9 | KYC/AML basics, CKYCR, account types, lien, chargeback/dispute flow | RBI Master Direction on KYC |
| 10 | Lending: EMI, amortisation, day-count conventions, prepayment, moratorium, NPA classification | Your own project (below) |
| 11 | Core banking products: what CBS modules exist (CASA, loans, trade finance, treasury), batch vs online | Finacle / TCS BaNCS product pages |
| 12 | Revision + write the 3 STAR stories | — |

**Free reading list, ~6 sources, no courses, no fees:**
1. RBI Master Direction — KYC (rbi.org.in)
2. NPCI — UPI / IMPS / NACH / AEPS product docs
3. SBI or HDFC annual report — the "Notes to Accounts" section on GL and advances
4. ISO 8583 message format overview (Wikipedia is enough to start)
5. ISO 20022 `pain.001` / `pacs.008` message samples
6. Finacle and TCS BaNCS product pages — to learn the vocabulary of core banking

### Project 2 — Reconciliation engine (the differentiator)

```
Input:  two CSVs — internal ledger postings, bank statement lines
Rules:  exact match on (amount, value_date, reference)
        fuzzy match on (amount, date ±1) when reference is missing
Output: matched[], unmatched_internal[], unmatched_bank[], summary
        break report: classified by reason (timing, amount mismatch, missing ref)
```

Deliverables: pure matching functions, 25 tests, a CLI, a report generator.
**Why this is the strongest possible portfolio piece:** every bank-tech employer
has a reconciliation team, and almost no candidate has ever built one.

### Project 3 — Loan amortisation / EMI engine

```
Given: principal, annual rate, tenure, start date, day-count convention
Produce: schedule (period, opening, interest, principal, closing),
         total interest, prepayment scenarios, NPA flag after 90 DPD
```

Pure functions + 20 fixture tests. Reuses the exact discipline you already applied
to the retrieval evaluator and the fantasy scoring engine: **no database, no HTTP,
everything testable.**

### M2 (end week 12)

Three repos, two deployed, 60+ tests total, each README with an architecture
diagram and a "what I'd do at bank scale" section.

## 8. Phase 3 — applications (starts week 7, not week 13)

**Rule: apply before you feel ready.** M1 at week 6 is enough for Application
Support and junior Java roles. Waiting for M2 costs you two months of pipeline.

### Target list — 5 applications per week

| Tier | Companies |
|---|---|
| **A — bank-tech vendors** | C-Edge, Mphasis, LTIMindtree, Capgemini, Cognizant BFSI, TCS (BFSI units), Wipro |
| **B — core banking** | Infosys Finacle, Intellect Design, Nucleus Software, Oracle FSS, Temenos partners |
| **C — payments** | NPCI, FIS, Fiserv, ACI Worldwide, Euronet, Juspay, Razorpay, Cashfree, Zeta, Perfios |
| **D — private banks** | HDFC, ICICI, Axis, Kotak, IDFC First, Federal, Yes |
| **E — PSB adverts (passive)** | SBI, BoB, Canara, Union, PNB, Indian, Central, UCO, IOB, RBI |

Portals: `cedge.in/careers`, `naukri.com`, `linkedin.com/jobs` (filter: "banking"
+ "Java"), plus each company's own careers page (always prefer direct).

### The CV rule

One line must appear in the top third:
> **Backend engineer (3 yrs) building financial-grade APIs: double-entry ledgers,
> idempotent transactions, reconciliation and evaluated LLM systems.**

Then evidence lines with numbers. Laravel appears once, as a language, not as an
identity.

### Weekly application log

Keep `placement/bank-applications.csv`:

```
date,company,role,tier,source,status,next_action,notes
```

Five rows a week. By week 18 that's 60 applications — enough for 3–6 interview
loops statistically.

## 9. Phase 3 — interview preparation

### Question bank by category (build answers in week 9–12)

**Java / Spring (~40% of the interview)**
- `ArrayList` vs `LinkedList`; `HashMap` internals; `equals`/`hashCode` contract
- Streams: `map` vs `flatMap`, lazy evaluation, when not to use them
- Immutability, `final`, defensive copying
- Checked vs unchecked exceptions; where to catch
- Spring DI: constructor vs field injection and why constructor wins
- Bean scopes; singleton thread-safety trap
- `@Transactional`: propagation, self-invocation failure, rollback rules
- JPA: N+1 problem, lazy vs eager, `@Version` optimistic locking
- Idempotency and retries in a REST API

**SQL (~25%)**
- INNER vs LEFT vs FULL; how a LEFT JOIN silently becomes INNER
- `GROUP BY` + `HAVING` vs `WHERE`
- Window functions: `ROW_NUMBER` vs `RANK` vs `DENSE_RANK`
- `MERGE` / upsert; how to make a batch re-runnable
- Index selectivity; why a function on a column kills the index
- Reading an execution plan; what a full table scan costs
- Isolation levels; what a deadlock is and how you avoid it
- PL/SQL: block structure, cursor vs ref cursor, packages, bulk collect

**Banking domain (~20%) — the differentiator**
- What is CBS and which modules does it have
- NEFT vs RTGS vs IMPS vs UPI: amounts, timing, settlement model
- Clearing vs settlement; who is NPCI
- What is a nostro/vostro account
- Why double-entry, and what a GL posting looks like
- What is reconciliation, and why do breaks happen
- Why do payment APIs need idempotency keys
- ISO 8583: what is an MTI, what is a response code
- KYC, AML screening, CKYCR in one sentence each
- What happens when a UPI transaction fails after debit

**System design (~10%)**
- Design a UPI-style transfer service (idempotency, ledger, retries, status)
- Design a nightly reconciliation batch for 10 lakh transactions
- Design an EMI schedule service
- How do you handle duplicate requests and partial failures

**Behavioural (~5%)**
- 90-second intro (still unanswered from MOCK-01 — do it this week)
- Why banking? (answer: financial systems have invariants and audit trails — real engineering constraints, not CRUD)
- Why leaving your current role?
- STAR: the ₹6.75 → ₹0.18 call-cost project; the retrieval evaluation; the multi-tenant SaaS migration

### Mock cadence

One per week from week 7. Record yourself. Watch it back once. Fix one thing.

## 10. Category 5 — the PSB track, correctly sized

**Budget: 15 minutes per week. No exam prep until week 20.**

| Week | Action |
|---|---|
| **1** | **Check IBPS SO IT Officer eligibility against your degree. Write the answer here: ______.** If ineligible, this section is dead and you move on |
| Every Monday | Open the 10 bank career pages, scan for `IT / Systems / Technology / Specialist / Digital` |
| Only if an advert fits | Apply that week. Adverts are open 14–21 days |
| Week 20+ | **Only if** no offer has landed from Phases 1–3, start exam prep for the 2027 IBPS window |

PSB is the fallback, never the plan. It pays ₹12–16L but takes 14–18 months and
is decided by a written exam, not by anything you build.

## 11. Risks and kill criteria

| Risk | Signal | Response |
|---|---|---|
| Java isn't clicking | Week 4 and you can't write a tested class without a tutorial | Pivot to **Application Support / PL-SQL Developer** — SQL + triage, no Java depth. Lower ceiling, still in-band |
| No interviews by week 12 | 25+ applications, zero calls | It's the CV, not the skill. Rewrite the top third, get 3 referrals, apply to Tier A only |
| Interviews but no offer by week 18 | Repeated technical rejections | Diagnose from feedback. Most likely gaps: SQL depth or Java concurrency |
| Degree blocks IBPS | Week 1 check fails | Accept it. Category 5 becomes lateral SCO adverts only |
| Money pressure | You need income now | This plan runs **alongside your current job**. No income gap. Do not quit to study |
| Motivation collapse | Two missed weeks | Re-read §1. A missed week repeats; weeks never stack |
| Scope creep | You start a fantasy app / game platform / new research thread | **Stop.** Those are parked. This file is the plan |

**Non-negotiable rule: one plan, one direction, 26 weeks.** Every previous
project (game platform, fantasy league, Sampark AI features, money plans) is
**parked, not deleted** — they resume after an offer exists.

## 12. Milestones

| ID | Date | Criterion |
|---|---|---|
| **M0** | 25 Nov 2026 | IBPS eligibility answered · 5 applications sent · Java week 1 done |
| **M1** | 30 Dec 2026 | Ledger API live at a public HTTPS URL, 30+ tests, CI green |
| **M2** | 10 Feb 2027 | Ledger + reconciliation + EMI engine, 60+ tests, READMEs with diagrams |
| **M3** | 24 Mar 2027 | At least 3 interview loops completed |
| **M4** | 19 May 2027 | Offer signed in the ₹12–16L band |

If M1 slips past 6 Jan, the plan is 3 weeks behind and Phase 2 compresses — not
extends. The date is the constraint, not the syllabus.

## 13. What you are NOT doing for 26 weeks

| Parked | Why |
|---|---|
| Game platform / Ludo / fantasy league | Fun, no bank-tech signal |
| New LLM side projects | You already have enough AI evidence; the gap is Java + domain |
| Bank exam preparation | Wrong phase (week 20 at the earliest) |
| More platform research (Mercor, Microworkers, freelance) | Not compatible with 16 hrs/week of study |
| Paid certifications | No bank-tech hiring manager has ever asked a backend dev for one. Verify before spending a rupee |
| Branch/clerical roles | ₹25k, no tech, career dead end |

## 14. Start here — tonight, 45 minutes

1. **Open your degree certificate.** Check it against: 4-year B.E./B.Tech in
   CS/IT/ECE **or** PG in IT **or** graduate + DOEACC 'B'. Write the verdict in §10.
2. **Read your Givni appointment letter.** Find the notice period. Write it down.
3. **Install Java 21 + Maven.** Run `java -version`. Screenshot it.
4. **Create the repo:** `banking-tech/ledger-api`, `git init`, one README line:
   *"Double-entry ledger API in Spring Boot — phases 1–2 target."*
5. **Write 5 rows in `placement/bank-applications.csv`** — the five companies you
   will apply to in week 7. Not apply, just name them.

That's M0 started. Tomorrow: Java week 1, day 1 — types, collections, one CLI app.

---

## Appendix A — vocabulary you must be able to define in one sentence

CBS · CASA · GL · posting · double-entry · nostro · vostro · NEFT · RTGS · IMPS ·
UPI · AEPS · NACH · BBPS · clearing · settlement · NPCI · ISO 8583 · MTI ·
response code · ISO 20022 · pain.001 · pacs.008 · KYC · CKYCR · AML · lien ·
chargeback · reconciliation · break · DPD · NPA · EMI · amortisation · moratorium ·
day-count convention · idempotency · batch job · EOD · BOD · core banking ·
middleware · MQ

## Appendix B — the four sentences that make you sound like a bank engineer

1. "Every money movement is a double-entry posting; the balance is derived, never stored."
2. "Payment writes are idempotent on a client key — a retry must never double-debit."
3. "Reconciliation compares the internal ledger to the bank statement and classifies breaks by cause, not by count."
4. "Batch jobs are re-runnable: `MERGE` semantics, no partial state, and the run is idempotent end to end."

Those four sentences are worth more in a bank-tech interview than 50 LeetCode
problems.
