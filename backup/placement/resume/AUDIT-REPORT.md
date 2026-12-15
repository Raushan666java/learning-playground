# Resume Audit Report

**Date:** 2026-10-26
**Deliverables:** A = AI Engineer (`Raushan_Kumar_AI_Engineer.pdf` / `.docx`), B = Backend Engineer (`Raushan_Kumar_Backend_Engineer.pdf` / `.docx`)
**Supersedes:** `AUDIT-AI-COE.md` (merged into this file, then removed)

---

## 0. Instruction applied: ApexPillar removed, and what that cost

At your request, every ApexPillar Technologies reference was removed from both resumes.
Because those systems were ApexPillar work, this also removed:

| Removed item | What it was proving |
|---|---|
| 9 production client applications | Breadth of delivery, multi-domain ownership |
| OnRoute ERP (outdoor advertising) | Job-card-to-invoice workflow, approvals, GST invoicing |
| Construction ERP | 90+ models, TDS, retention, payroll, tool ledger, loans/EMIs |
| Razorpay, Cashfree, Twilio integrations | Payment and webhook engineering with idempotency |
| "Founder and Lead Developer, 2022 - Present" | A 4-year continuous employment block |
| `apexpillar.tech` | A second verifiable link |

**What is left:** Givni Private Limited (2024 - Present, production multi-tenant SaaS) and
Digital Innovations (2023 - 2024, internship). Plus four self-built AI services.

**Honest assessment:** Deliverable A survives this well because its evidence is the AI
work, and the AI work was never ApexPillar's. **Deliverable B is materially weaker.**
A backend resume wants many systems, migrations and integrations; that was exactly the
ApexPillar body of evidence. Backend now rests on one production SaaS plus four services.

**If you change your mind,** section 9 shows how to restore the evidence without naming
the company. You do not have to choose between "hide ApexPillar" and "lose four years".

---

## 1. Source inventory

**Identity and contact**
- Raushan Kumar, Patna, Bihar; open to relocation (Mumbai, Bengaluru, Hyderabad) or remote
- raushan919962@gmail.com, +91-8789283403
- linkedin.com/in/raushan-kumar-477465250, github.com/Raushan666java
- B.Tech CSE, Maharshi Dayanand University, Rohtak, Haryana, 2023

**Employment**
| Role | Company | Dates | Type |
|---|---|---|---|
| Full-Stack Developer | Givni Private Limited | 2024 - Present | Full-time, production |
| Intern, Full-Stack Developer | Digital Innovations | 2023 - 2024 | Internship |

**Verified technology** (each backed by a dependency file or source file)
Python, FastAPI, Pydantic, uvicorn, OpenAI SDK, LangChain, `langchain-chroma`, ChromaDB,
Redis, faster-whisper, MySQL (`aiomysql`/`pymysql`), PHP 8.3, Laravel 13, Eloquent,
Blade, n8n, Docker, docker-compose, Nginx, Cloudflare Tunnels, Git, GitHub Actions,
Hetzner VPS, Linux, JavaScript, SQL.

**Projects on disk**
| Project | Location | Classification |
|---|---|---|
| RAG Document Assistant | `09-projects/rag-chatbot` | Personal / portfolio, containerised |
| Speech-to-Notes Assistant | `09-projects/meeting-assistant` | Personal / portfolio, containerised |
| AI Telecalling Platform | `09-projects/ai-telecalling` | Internal product, documented, not verified live |
| Distributed AI Memory Server | self-hosted VPS | Personal infrastructure |
| Document Intelligence | `09-projects/document-intelligence` | Scaffold - **not claimed** |
| ML Pipeline | `09-projects/ml-pipeline` | No model code found - **not claimed** |
| Sales Analytics | `09-projects/sales-analytics` | Full-stack demo - **not claimed** |
| Resume Screener | `09-projects/resume-screener` | Portfolio - **not claimed** |
| API FastAPI, Fullstack App | `09-projects/` | Practice - **not claimed** |

**No certifications exist.** The old placeholder section was removed; nothing is claimed.

---

## 2. Timeline and consistency findings

1. **Concurrency problem is now gone.** Givni (2024 - Present) alongside a founder role
   (2022 - Present) was the single most likely interview objection. With ApexPillar removed,
   the timeline reads: graduate 2023 -> Digital Innovations 2023-2024 -> Givni 2024-Present.
   Contiguous, no overlap, no gap.
2. **"3+ years" now has a thinner base.** It previously rested on 2022. It now rests on
   2023 - Present, which is 3 years and 3 months. The claim still holds, but the margin is
   thin. If your Digital Innovations start date was late 2023, change the phrase to
   "3 years" rather than overstate.
3. **Titles are not AI titles.** Both roles are Full-Stack / Intern. Nothing in this
   report should be read as implying an AI job title. The AI credibility comes from the
   project evidence, which is how it should be for a junior AI role.
4. **No ApexPillar gap is visible.** Graduation (2023) and first employment (2023) are
   adjacent, so removing 2022 does not create a hole on the page.

---

## 3. Project audit

Every project below was read from source, not from memory.

| # | Project | Purpose | Your contribution | Stack (verified) | Key decisions | Verified results | Link |
|---|---|---|---|---|---|---|---|
| 1 | RAG Document Assistant | Answer questions over uploaded PDFs with citations | Full build | FastAPI, LangChain, `langchain-chroma`, ChromaDB, OpenAI embeddings, Redis, JWT, Docker | 1000/200 chunking with page metadata; provider abstraction over the embedding model; Redis TTL session store | `top_k=4`; answers return filename + page; 3 protected endpoints | none public |
| 2 | Speech-to-Notes | Turn recordings into summaries, action items, email drafts | Full build | FastAPI, OpenAI, faster-whisper, Pydantic, Docker | `response_format={"type":"json_object"}` at `temperature=0.3`; regex fallback parser; dual STT path | 7 endpoints counted in `routes/meetings.py` | none public |
| 3 | AI Telecalling Platform | Outbound AI calling campaigns | Full build | FastAPI, OpenAI, Ollama, MySQL, React, Docker | `TelephonyProvider` ABC; LLM dispatcher with cost-based Ollama fallback; 9-state machine; campaign guards | 9 states; cost model 6.75 -> 0.18 INR/call | none public |
| 4 | Distributed AI Memory Server | Persistent memory for agents | Full build | FastAPI, ChromaDB, Cloudflare Tunnels, Hetzner | Session-scoped namespaces; self-hosted instead of managed vector DB | removes managed DB dependency | none public |
| 5 | RP Fitness Gym ERP (Givni) | Gym operations SaaS | Delivery engineer | Laravel 13, PHP 8.3, MySQL, Vue | Multi-tenant model, recurring billing, UPI flow | in daily production use | internal |

**Duplicate check:** passed. RP Fitness appears once, in experience - not repeated as a
project. The WhatsApp AI pipeline is a feature described once, under Givni. No project is
a feature of another.

**Gaps found in every project:** no tests, no public repository link, no live demo, no
usage numbers, no latency or cost measurements. The resumes do not claim any of these.

---

## 4. How A and B differ

| | Deliverable A (AI) | Deliverable B (Backend) |
|---|---|---|
| Headline | AI Engineer - Python, LLM, RAG, FastAPI | Backend Engineer - Python, Laravel/PHP, REST, MySQL |
| First project | RAG Document Assistant | AI Telecalling Platform |
| RAG framing | retrieval chain, hallucination control, citations | service layer, JWT, Redis TTL |
| Speech framing | structured JSON output, temperature, fallback parser | 7-endpoint REST pipeline, Pydantic contracts |
| Skills order | AI/LLM before data | Data and security before AI |
| Experience emphasis | AI pipeline first | schema/billing/performance first |

Both share employment dates, education, contact details and the same verified numbers.
No fact appears in one and contradicts the other.

---

## 5. ATS and formatting validation (measured, not asserted)

| Check | A | B |
|---|---|---|
| PDF pages | 1 | 1 |
| Ligature characters in extracted text | 0 | 0 |
| Section headings extract as whole words | yes | yes |
| Reading order (summary -> skills -> experience -> projects -> education) | correct | correct |
| Clickable links in PDF | 3 | 3 |
| Hyperlinks in DOCX | 3 | 3 |
| Tables, columns, graphics, skill bars | none | none |
| Unicode beyond ASCII in text | none | none |
| Rendered page inspected for clipping/overlap | clean | clean |
| DOCX page size | A4 | A4 |

Typography is single-column Calibri, body 9.4pt, headings uppercase with a hairline rule,
name as the only large element. Both PDFs have roughly 12% bottom margin free - deliberate,
so Word and Google Docs round-trips do not push a line onto page 2.

---

## 6. Requirement coverage (TTBS Junior AI Engineer, still the working target)

| Requirement | A | B | Note |
|---|---|---|---|
| Python | Strong | Strong | |
| Prompt engineering | Strong | Moderate | structured output + temperature + fallbacks |
| LLMs (OpenAI / Azure) | Strong / none | Moderate / none | Azure still absent - do not add |
| RAG + embeddings + vector DB | Strong | Strong | project 1 in A |
| Model into APIs | Strong | Strong | |
| LangChain | Strong | Moderate | |
| Docker / deployment | Strong | Strong | |
| Lightweight ML (RF/XGB) | **Gap** | **Gap** | no model code exists |
| Training / validation | **Gap** | **Gap** | |
| Cost / latency judgement | Strong | Moderate | 6.75 vs 0.18, Redis TTL, top_k |

The two gaps are genuine and must be closed by building, not by wording.

---

## 7. Fact-by-fact disposition (Step 7 check)

| Fact | Action | Reason |
|---|---|---|
| Givni employment, dates, location | Preserved | Verified |
| Digital Innovations employment, dates | Preserved | Verified |
| B.Tech, MDU, 2023 | Preserved | Verified |
| Contact details | Preserved | Verified |
| 9 client applications | **Omitted** | ApexPillar work, removed at your request |
| OnRoute ERP, Construction ERP | **Omitted** | ApexPillar work |
| Razorpay / Cashfree / Twilio integrations | **Omitted** | ApexPillar work |
| LangGraph, MCP, Anthropic, Java, Spring Boot, TypeScript, Whisper | **Omitted** | No code evidence (see section 8) |
| "hundreds of active members" | **Omitted** | Unverifiable |
| RAG Document Assistant | **Added** | Full source in `09-projects/rag-chatbot` |
| Speech-to-Notes Assistant | **Added** | Full source in `09-projects/meeting-assistant` |
| Ollama fallback in LLM layer | **Added** | `llm.py` dispatcher |
| 7 REST endpoints | **Added** | Counted in `routes/meetings.py` |
| 1000/200 chunking, top-4 retrieval | **Added** | `services/rag.py` settings |
| INR 6.75 -> 0.18 per call | **Reworded** | Now stated as a cost model, not achieved cost |
| "RAG over vector databases" (skill only) | **Moved** | Now backed by project 1 |
| Telephony "Twilio, Exotel, Tata SIP" | **Reworded** | Bland.ai implemented; others pluggable |
| Laravel 10-13 / PHP 8.1-8.3 | **Narrowed** | Only Laravel 13 / PHP 8.3 is now evidenced |

---

## 8. Unsupported claims found and removed

| Claim | Evidence check | Verdict |
|---|---|---|
| LangGraph | no `langgraph` dependency; one seed string in `final_e2e.py` | fabricated by drift |
| MCP | `laravel/mcp` installed, registrations commented out | not implemented |
| Anthropic API | no SDK, no call site | not used |
| Java, Spring Boot | no Java source in any repo | not used |
| TypeScript | no `.ts`/`.tsx` in the cited projects | not evidenced |
| Whisper in production | `faster-whisper` commented out in `requirements.txt` | modelled only |
| "hundreds of active members" | no data source | unverifiable |

These are the difference between a resume that survives a technical round and one that
does not. Keeping them would have been the cheapest way to lose an interview.

---

## 9. Restoring the ApexPillar evidence without naming the company

If you want the ERP and integration evidence back while keeping the company name off:

```
Independent Client Work | 2022 - 2024 | Remote
- Delivered 9 client applications across construction, outdoor advertising,
  insurance, matrimony and CRM domains.
- Construction ERP: 90+ models covering projects, GST, TDS, retention, payroll
  and contractor billing.
- Outdoor advertising ERP: job-card-to-invoice workflow with approvals and GST invoicing.
- Integrated payment and messaging gateways with idempotent webhook handling.
```

This is truthful - it describes work you did - it is verifiable in code, and it removes
the company name. It restores most of what Deliverable B lost. Say the word and I will
rebuild both documents with it.

---

## 10. Prioritized corrections before applying

| Priority | Action | Why |
|---|---|---|
| 1 | Decide on section 9 | Backend deliverable is thin without it |
| 2 | Put the four AI projects on GitHub with READMEs | Every project currently has no public link; a recruiter cannot verify any of it |
| 3 | Add one classical ML project (split, metric, confusion matrix) | Only mandatory requirement with zero coverage |
| 4 | Add retrieval evaluation (20 labelled pairs, hit-rate@k) | Turns project 1 into an engineering story |
| 5 | Confirm the "3+ years" start month | Now rests entirely on 2023 - Present |
| 6 | Azure: only if you actually deploy something | Do not add on reading alone |

---

## 11. Questions I need answered

1. **Is ApexPillar gone permanently,** or should it return as "Independent Client Work"
   (section 9)? This is the one decision that changes Deliverable B substantially.
2. **Are the four AI projects public on GitHub?** If yes, send repository URLs - each
   project should carry its own link.
3. **Do you use TypeScript anywhere** with real `.ts` source? It stays out until then.
4. **Any Azure exposure** at all, even free tier? It stays out until then.
5. **Any real users** for the telecalling platform or the RAG service? Give me the shape
   and I will phrase it without overstating.
6. **Exact month you started at Digital Innovations,** so "3+ years" is defensible.

---

## 12. Regeneration

```powershell
& "C:\Program Files\Google\Chrome\Application\chrome.exe" --headless=new --disable-gpu `
  --no-pdf-header-footer `
  --print-to-pdf="C:\xampp\htdocs\learning-playground\placement\resume\Raushan_Kumar_AI_Engineer.pdf" `
  "file:///C:/xampp/htdocs/learning-playground/placement/resume/Raushan-Kumar-Resume-AI-Engineer.html"
```

Swap the filename for the Backend pair. DOCX files are regenerated by `build_docx.py`
in this folder (`python build_docx.py`); it holds the same content as the HTML files, so
edit both when a fact changes.
