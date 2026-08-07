# Resume Content Guide — Build a Shortlist-able Resume

> Resume is the gate BEFORE the interview. Service companies filter on aptitude + ATS keywords.
> Product/startup teams read the PROJECT section for 30 seconds. This guide gives you the formula,
> the bullets to write today (Day 1-7), and the ATS rules. Fills in the existing
> `20-portfolio/practice/resume-template.md`.

---

## The 3 rules that beat 90% of resumes

1. **Every bullet has a number.** "Built RAG search" → "Built RAG search serving 5k docs at p99 1.4s, recall@3 0.82". If a bullet has no metric, it's a sentence, not a bullet.
2. **Order: Experience → Projects → Skills → Education.** Education FIRST only for campus/fresher programs where it's the main filter.
3. **Match the JD.** Different keywords per application; keep one master resume, export variants per target role (ML Engineer vs AI Engineer vs Data Scientist).

---

## Section-by-section formulas

### Header
Name, phone, email, GitHub, LinkedIn, (optional) personal site, city. One line, clean, no photo in
most of India/ATS context unless asked. Keep GitHub/LinkedIn URLs consistent with resume name.

### Summary (2 lines max — fresher can skip)
"AWS-certified ML engineer, 3 deployed ML products: RAG search, fraud scoring, churn prediction.
Specialize in LLM apps: retrieval, eval, serving."

### Skills — a 3-column table wins ATS
- Languages: Python, SQL, JavaScript
- ML/DL: scikit-learn, PyTorch, Hugging Face, LangGraph
- LLM stack: OpenAI API, Qdrant, RAGAS, vLLM
- MLOps/Cloud: Docker, Kubernetes, GitHub Actions, AWS (S3, EC2)
- Never list 25 skills; top 12, and every one must appear in a bullet somewhere.

### Projects (the money section — 3 projects max, 3-4 bullets each)
Formula per bullet: **What** + **How** + **Number/result**.
Example (use your RAG capstone):
- "Built production RAG search over 10k legal docs: sentence-window chunking (300-500 tokens,
  overlap 10%), bge-m3 embeddings, HNSW index in Qdrant"
- "Hybrid retrieval: BM25 + dense, reciprocal rank fusion, cross-encoder rerank — recall@3
  0.71 → 0.82 vs dense-only"
- "Grounded answering with citation checks; LLM-as-judge eval (30 QA pairs, 0-5 rubric):
  faithfulness 4.6/5, hallucination rate < 5%"
- "Deployed as Dockerized FastAPI with CI (pytest + lint), p99 1.4s on free-tier host, demo: URL"

### Experience — even internships count
Same formula: action verb + how + number. "Optimized SQL queries → cut report time 62%."
If you have no work experience, rename section "Relevant Experience" and use academic/lab
projects + hackathons with the same discipline.

### Education
Degree, college, year, CGPA (if ≥ 7.5), relevant coursework line (only if space).

---

## The ATS cheat-sheet

- Save as PDF (not docx unless asked); file name: `Raushan-ML-Engineer.pdf`
- One column layout (two-column resumes break ATS parsers)
- Standard section headers only: Experience, Projects, Skills, Education, Certifications
- Spell out first use: "Machine Learning (ML)" — parser + human both happy
- Keywords from the JD appear VERBATIM (if JD says "RAG pipelines", write "RAG pipelines", not "retrieval systems")
- No images, graphs, icons, tables for core sections; no emoji
- One page for fresher/1-2 years; two max after
- No fabricated dates or companies — background checks are real

---

## The story you must be able to tell (practice out loud)

For EVERY bullet on the resume, be ready to answer:
- "Walk me through that bullet." (30-sec version: problem → approach → result → numbers)
- "What did you personally do vs the team?" (own it: specific component names)
- "What would you do differently?" (honest trade-off + improvement)

If you can't tell the story of a bullet, delete the bullet.

---

## Portfolio adds (Day 20)

- GitHub: pin the RAG project, README first screen shows architecture + eval table + demo link
- One 2-minute Loom/YouTube demo embedded in the README
- LinkedIn: "Open to work", featured section with the project + one short post
  ("I built RAG search over X — here are 3 things I learned") — this post IS your referral bait
- Personal site (optional): one page, 3 projects, no over-engineering

---

## Apply flow (Days 20-30)

1. 5 applications/day is plenty if targeted; 10/day spray kills quality.
2. Cover letter = 4 lines: why this role, your strongest relevant number, one line on the company's product.
3. Referrals > cold applications: 3x response rate. Ask on LinkedIn for a 10-minute chat first.
4. Track applications in a sheet: company, role, date, link, status, next action.
5. Response in 48h of an interview: thank-you email with one specific topic from the conversation.

---

## Checklist

- [ ] Master resume draft (Day 1)
- [ ] 3 project bullets with numbers (Day 3)
- [ ] ATS-verified PDF export (Day 7)
- [ ] Resume v2 — 2 pages max, no fluff (Day 20)
- [ ] GitHub pinned + demo video (Day 23)
- [ ] LinkedIn featured + open-to-work (Day 20)
- [ ] Application tracker sheet created (Day 20)
- [ ] 15 applications sent (Day 30)
- [ ] 5 referral chats requested (Day 28)