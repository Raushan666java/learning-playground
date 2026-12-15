# RESUME PLAYBOOK — how to use, tailor and defend the resume

> Companion to `Raushan-Kumar-Resume-AI-Engineer.md` and `Raushan-Kumar-Resume-AI-Engineer.html`
> (open the HTML in a browser → Print → Save as PDF = the file you actually send).

---

## 1. The one rule

**One master resume, many tailored copies.** Never send the master unchanged.
Change exactly three things per application:

1. **Summary line 1** — mirror the JD's role title.
2. **Top 6 skills** — reorder so the JD's keywords appear first.
3. **Project order** — put the project closest to the JD's stack on top.

Everything else stays. 10 minutes per application, not 2 hours.

---

## 2. Summary variants (pick one, edit the company line)

**A — AI Engineer, general (default)**
> AI Engineer with 3+ years of production software experience, now specialising in LLM
> applications built on a backend foundation. Ships end-to-end systems: Python + FastAPI
> services, RAG retrieval over vector databases, LangGraph agent workflows, and Docker
> deployments on Linux. Author of a 1,900+ lesson open-source AI engineering curriculum.

**B — Agentic AI startup**
> Agent-focused AI Engineer with 3+ years of production backend experience. Builds
> tool-calling agents and multi-step workflows with LangGraph and MCP, backed by
> self-hosted vector memory (FastAPI + ChromaDB) and deterministic guardrails. Comfortable
> owning a feature from prompt design to deployed container.

**C — Enterprise / AI CoE (e.g. Tata Tele, banks, services)**
> Software Engineer with 3+ years of enterprise delivery in Laravel/PHP, now applying that
> production discipline to AI systems in Python. Delivered AI-assisted automation
> (WhatsApp support bots, media pipelines) in live business environments and maintains a
> 1,900+ lesson engineering curriculum. Strong on integration, security and maintainability.

**D — LLM / RAG engineer**
> LLM application engineer with 3+ years of backend experience and a focus on retrieval
> quality. Designs chunking, embedding and evaluation for RAG pipelines on PostgreSQL and
> ChromaDB, serves them through FastAPI, and instruments them for latency and accuracy.

---

## 3. Keyword map (ATS)

Paste the JD into a scratch file, then check which of these it names. Any keyword the JD
uses must appear **verbatim** somewhere in your resume (skills, bullets or projects).

| Bucket | Keywords you can honestly claim |
|---|---|
| Language | Python, PHP, TypeScript, JavaScript, SQL, Java, Bash |
| AI | LLM, RAG, embeddings, vector database, prompt engineering, function calling, agents, LangGraph, LangChain, MCP, Whisper, fine-tuning concepts |
| API | FastAPI, REST, Laravel, Spring Boot, webhooks, authentication, rate limiting |
| Data | PostgreSQL, MySQL, Redis, ChromaDB, indexing, query optimisation, schema design |
| Ops | Docker, GitHub Actions, CI/CD, Linux, Nginx, Cloudflare, VPS, deployment, monitoring |
| Practice | system design, OOP, DSA, code review, agile, multi-tenant, scalability |
| Laravel / PHP | Laravel, PHP, Eloquent, Blade, queues, jobs, Sanctum, Composer, PHPUnit, Artisan, multi-tenancy, RBAC |
| Soft | cross-functional collaboration, documentation, mentoring, ownership |

**Do not add** Kubernetes, Terraform, Kafka, Spark, SageMaker, Databricks or "5 years ML
in production" until you have actually run them. One probed lie kills the loop.

---

## 4. Bullet formula (for every new bullet you write)

```
[Action verb] + [what you built] + [technology] + [measurable outcome]
```

Good: *"Cut invoice generation from 40s to 3s by replacing per-row queries with a single
aggregate query and Redis caching."*
Bad: *"Worked on performance improvements."*

Weak verbs to delete: worked on, helped, involved in, participated, assisted, handled.
Strong ones: built, shipped, designed, cut, reduced, automated, migrated, owned, scaled.

---

## 5. Truth rules (protect the loop)

- Every number must survive "walk me through how you measured that".
- "Hundreds of members" is safe — you can name the deployment.
- Percentages you have not measured: either measure them or drop the number and keep the
  mechanism (e.g. "cached hot reads in Redis to cut repeat queries" instead of "−40%").
- Never claim a project as shipped if it is a plan. `placement/12-Week-Day-by-Day-Plan.md`
  lists the two proof arcs (telecalling agent, RAG + Docker + Azure) — add them to this
  resume the week each one is live, not before.

---

## 6. Numbers to confirm before the first send

| Where | Placeholder | What to do |
|---|---|---|
| Header | phone | done: +91-8789283403 (verify it is the number you answer for recruiter calls) |
| Education | college name | MDU is the university; add the affiliated college name if it differs, e.g. "XYZ Institute of Technology (affiliated to MDU)" |
| Education | no CGPA shown | add `CGPA: X.X/10` only if 8.0 or above; otherwise leave it out |
| Certifications | section removed | add only real, completed certifications with the year |
| Givni bullets | "hundreds of active members" | replace with the real member count if you know it |
| Givni bullets | WhatsApp bot coverage | e.g. "handles ~70% of inbound inquiries" — only if you can defend the tally |
| ApexPillar | number of clients delivered | real count, e.g. "6 client projects" |
| Telecalling platform | "~₹6.75 → ~₹0.18 per call" | say **modelled** out loud; add the measured figure once a real campaign bill exists |
| Telecalling platform | call volume / leads processed | add if you have a real campaign total, e.g. "1,200 calls across 3 campaigns" |
| Knowledge base | "1,900+ lessons" | confirm from `ai-engineering-journey` README before sending |

Anything you cannot confirm: delete the number, keep the sentence.

---

## 7. 30-second recruiter scan test

A recruiter reads: name → current title → company → top skills → most recent bullet.
Check in this order:

- [ ] Title reads "AI Engineer" or "Software Engineer (AI)" — not "Full-Stack Developer"
- [ ] Python appears in the top three skills
- [ ] One AI/LLM word (RAG / LLM / agent) appears within the first 10 lines
- [ ] Most recent role has at least one shipped-product bullet
- [ ] GitHub link works and pins show at least 2 AI repos with READMEs
- [ ] No salary, no notice period, no photo, no "references available"

---

## 8. Format and file rules

- Single column, no tables in the *sent* version (the markdown table here renders fine as
  text; in Word/Google Docs use plain lines).
- PDF only. Filename: `Raushan_Kumar_AI_Engineer.pdf`.
- Fonts: Calibri / Arial / Helvetica, 10–11pt body, 14pt name.
- One page for the experience section + projects; writing section may spill to page 2.
- No header/footer text — ATS often drops it.
- Spell out "Large Language Model (LLM)" once, then use LLM.

---

## 9. Per-application checklist

- [ ] Role title mirrored in summary
- [ ] Top 6 skills reordered to match JD
- [ ] Project order matches JD stack
- [ ] JD keywords present verbatim (checked against §3)
- [ ] No keyword claimed that you cannot defend for 2 minutes
- [ ] Export to PDF, open it, confirm one-page layout survived
- [ ] Filename correct
- [ ] Logged in `placement/interview-tracker.md` (company, role, date, source, referral?)

---

## 10. Interview defence map

Every claim on the resume maps to a story you must be able to tell in 60 seconds:

| Resume claim | Story to prepare |
|---|---|
| AI telecalling platform (flagship) | the 60-second arc: problem (SMB sales calls don't scale) → design (provider-agnostic telephony + state machine) → hardest bug (illegal state jump / failed webhook retry / recording not landing) → result (campaign ran, leads scored, cost per call down). Then have answers ready for: latency budget, barge-in, DND compliance, idempotent webhooks, why a state machine instead of free-form prompting |
| WhatsApp AI support pipeline | the failure modes you hit (hallucinated answer, loop, bad intent routing) and the guardrail you added |
| Distributed AI Memory Server | why self-hosted instead of Pinecone; chunking and retrieval choices; latency numbers |
| RP Fitness Gym ERP | the money path: UPI webhook → idempotency → ledger consistency |
| 1,900+ lesson knowledge base | why you write, how you keep it accurate, how you'd teach a junior |
| Laravel → AI transition | the honest arc: production discipline carried over, what you had to unlearn |

If a claim has no story, remove the claim. Empty bullets are cheaper than blown interviews.

---

## 11. Positioning Laravel (your strongest asset, not a weakness)

Most "how to break into AI" advice says delete PHP. **That advice is wrong for you.**

Your 3 years of Laravel is not a gap to hide - it is the thing most AI bootcamp
graduates cannot offer: you have shipped software that handles money, roles, PDFs,
notifications and support tickets for real businesses. AI teams are drowning in
prototypes that never reach production. You are the opposite.

### The three-sentence script (say it out loud until it is automatic)

> "I spent three years building production Laravel systems - ERPs, CRMs, payments,
> multi-tenant SaaS. That gave me the part AI projects usually fail at: shipping and
> operating software. Then I moved the same discipline into Python and LLM systems -
> FastAPI services, RAG, agent workflows - and shipped an AI telecalling platform with
> a state machine, cost tracking and webhook reliability. So I am not a PHP dev learning
> AI, I am an engineer who can take an AI feature from demo to production."

### Rules

- **Never apologise for PHP.** If asked "why not Python from the start", answer:
  "Because Laravel is where I learned production - queues, migrations, RBAC, billing,
  deployment. I brought that to Python, not the other way round."
- **Lead with the overlap, not the switch.** Multi-tenant SaaS, queues, webhooks,
  idempotency, RBAC and audit logs are the same problems in an AI product.
- **Show the bridge.** `laravel/mcp` and the Laravel AI SDK mean your existing Laravel
  systems can expose tools to agents. That is a live, hireable skill: "make our internal
  systems agent-accessible."
- **Do not claim PHP roles are behind you.** If the market pays for Laravel while you
  land an AI role, taking Laravel contract work is a legitimate bridge, not a retreat.
- **Keep version specifics honest.** You have shipped Laravel 10, 12 and 13 on PHP 8.1-8.3.
  Saying "Laravel 13" signals currency - interviewers do check.

### What to say if they ask "can you work in a Python-only team?"

> "Yes - the telecalling platform is Python: FastAPI, async webhooks, MySQL, a React
> dashboard. Laravel was my training ground for architecture and operations; Python is
> where I now build. I have been writing Python daily for the last year across DSA, the
> FastAPI services and the agent work."

### Bullet bank (pick 2-3 for a Laravel-heavy JD)

- "Migrated a legacy Laravel 10 codebase to Laravel 12 / PHP 8.2, removing deprecated
  dependencies and cutting upgrade risk before an audit."
- "Cut N+1 query load across 12 admin screens by replacing lazy relations with eager
  loading and indexed filters."
- "Built a PDF and Excel document pipeline (DomPDF, FPDI, Maatwebsite) generating
  signed, multi-page invoices and statements."
- "Implemented role-based access and audit trails across 9 client applications using
  Spatie Permission and Activity Log."
- "Integrated Razorpay, Cashfree and Twilio with idempotent webhook handling and retry
  safety, so payment events never double-post."

Only use a bullet if you actually did it - but every one of these matches code that
exists in your projects, so check the repo, then claim it confidently.

---

## 12. Working-professional tone (the difference that gets shortlisted)

A fresher resume says what you *know*. A working professional's resume says what you
*own*. Same facts, different frame. With 3+ years you are no longer allowed to sound like
a learner - recruiters price you by the sentence you write.

### Rewrite rules

| Fresher framing (avoid) | Professional framing (use) |
|---|---|
| "Worked on a Laravel ERP project" | "Shipped an ERP into daily production use by hundreds of members" |
| "Used Python and FastAPI" | "Owned the FastAPI service that ingests call webhooks" |
| "Helped with deployment" | "Owned deployment, scaling and incident response on Linux VPS" |
| "Learned AI/ML concepts" | "Designed retrieval and evaluation for a RAG pipeline" |
| "Built CRUD APIs" | "Delivered 9 client applications with RBAC, audit trails and payment integrations" |
| "Familiar with Docker" | "Containerised services and deployed them on Linux VPS" |

### Three rules

1. **Every role gets a scope line.** One italic sentence under the title that states the
   size of what you own: team, users, applications, systems. That line alone signals
   seniority more than any adjective.
2. **Lead each bullet with a shipped noun, not a verb of effort.** "Shipped",
   "Delivered", "Owned", "Architected", "Reduced" - never "worked", "helped", "assisted",
   "participated".
3. **No aspiration language.** Delete "seeking to learn", "eager to grow", "passionate
   about AI". Keep the one target line in the summary and nothing else.

### ATS parse test (do this before every send)

1. Export the HTML to PDF (Chrome, Print, Save as PDF, A4, margins default).
2. Open the PDF, press Ctrl+A, Ctrl+C, paste into Notepad.
3. If the paste reads in the same order as the page - name, skills, roles, dates,
   education - the ATS will read it too.
4. If you see one long run-on line with no line breaks, or missing dates, the layout
   broke: usually columns, tables or a text box crept in.
5. Paste the same text into a free ATS checker (Jobscan, Resumeworded) once for the
   target job description and fix only the missing hard keywords.

### Format rules the new files already follow

- Single column, no tables, no text boxes, no images, no header/footer.
- Skills as `Category: item, item, item` lines - parsers read these reliably.
- ASCII punctuation only (no dashes, arrows or rupee symbols that break encoding).
- Standard headings: Professional Summary, Core Skills, Professional Experience,
  Projects, Education.
- Dates as `2024 - Present`, placed right after the company on the same line.
- Abbreviations spelled out on first use: Large Language Model (LLM),
  Retrieval-Augmented Generation (RAG), Model Context Protocol (MCP).

### Three files, three jobs

| File | Use it for |
|---|---|
| `.html` | open in Chrome and click **Export to PDF** (top right). Print settings: A4, margins default, background graphics off. Output is measured at exactly one page. |
| `Raushan_Kumar_AI_Engineer.pdf` | the pre-generated one-page PDF, ready to attach. Regenerate after any edit. |
| `.txt` | paste into Workday, Naukri, Lever, Greenhouse and other form fields |
| `.md` | the editable source of truth - change here first, then regenerate |

Regenerate the PDF from the command line after editing the HTML:

```powershell
& "C:\Program Files\Google\Chrome\Application\chrome.exe" --headless=new --disable-gpu `
  --no-pdf-header-footer `
  --print-to-pdf="C:\xampp\htdocs\learning-playground\placement\resume\Raushan_Kumar_AI_Engineer.pdf" `
  "file:///C:/xampp/htdocs/learning-playground/placement/resume/Raushan-Kumar-Resume-AI-Engineer.html"
```


