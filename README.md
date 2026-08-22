# Learning Playground

Everything for placement prep and AI/ML practice.

## Structure

| Area | Path | What's Inside |
|------|------|---------------|
| DSA | `dsa/` | Pattern-wise problems, LeetCode solutions |
| AI/ML | `ai-ml/` | Algorithms from scratch, notebooks, DL |
| System Design | `system-design/` | LLD, HLD, case studies |
| Projects | `projects/` | End-to-end ML and full-stack apps |
| Languages | `languages/` | Python, TypeScript, SQL fundamentals |
| DevOps/MLOps | `devops-mlops/` | Docker, CI/CD, MLflow, cloud |
| Notes | `notes/` | Cheatsheets, interview Q&A, formulas |
| Tracker | `tracker/` | Daily logs, progress tracker, stats, weekly reviews |
| Journals | `journals/` | Daily journal entries (YYYY-MM-DD.md) |
| Placement Hub | `placement/` | All 25 modules: README + practice + interview Q&A |
| Learning Methods | `learning-methods/` | OODA, active recall, SM-2, Pomodoro, SQ3R, Feynman & more |

## Installation

```powershell
# One-time setup
powershell -File scripts/setup.ps1
# Or manually:
npm install -D typescript @types/node ts-node
pip install -r requirements.txt  # if doing ML work
```

## Quick Start

```powershell
# THE MAIN STARTING POINT
cat placement/index.md

# Study a module
cd placement/01-python
cat README.md           # What to learn
code practice/basics.py # Start coding

# Track everything
npm run dashboard       # Learning stats dashboard
npm run stats           # Progress stats
Copy-Item tracker/daily-log-template.md journals/2026-07-20.md

# Practice
npm run mock-dsa        # Random DSA problem
npm run coding-mock     # Timed coding round
npm run spaced-rep      # Spaced repetition review
```

## How to Use

1. Run `powershell -File scripts/setup.ps1` once to init everything
2. Start each day: copy `tracker/daily-log-template.md` → `journals/YYYY-MM-DD.md`
3. Follow `STUDY-PLAN.md` day by day
4. Update `tracker/progress-tracker.md` as you complete chapters
5. Run `npm run dashboard` to view learning stats
6. End each week with `tracker/weekly-review.md`

## Placement Hub (25 Modules)

```
placement/
├── 00-core-cs/       Core Computer Science
├── 01-python/        Python for AI
├── 02-sql/           SQL & Databases
├── 03-dsa/           Data Structures & Algorithms
├── 04-git-linux/     Git, Linux & CLI
├── 05-fastapi/       FastAPI & Backend
├── 06-docker-k8s/    Docker, K8s & Cloud
├── 07-system-design/ System Design
├── 08-ml/            Machine Learning
├── 09-dl/            Deep Learning & PyTorch
├── 10-nlp/           NLP & Transformers
├── 11-llms/          LLMs & Prompt Engineering
├── 12-rag/           RAG & Vector Databases
├── 13-agents/        AI Agents & LangGraph
├── 14-fine-tuning/   Fine-Tuning & PEFT
├── 15-eval/          AI Eval & Observability
├── 16-mlops/         MLOps & Production
├── 17-security/      AI Security & Guardrails
├── 18-multimodal/    Multimodal AI & Voice
├── 19-capstone/      Capstone Projects
├── 20-portfolio/     Portfolio & Branding
├── 21-interview/     Interview Preparation
├── 22-adv-agents/    Advanced AI Agents
├── 23-trending/      Trending AI/ML Platforms & Tools
├── 24-statistics/    Statistics & Mathematics
├── ai-engineering/   AI Engineering Subject Notes
├── aptitude/         Quant, Logical, Verbal
├── dsa-interview-book/ DSA 300 Problem Book
└── gap-closure/      30-Day Readiness Plan
```

Each module has: `README.md` (overview + key concepts), `practice/` (code templates), `interview/` (Q&A prep).

## Repo Rules

- Every algorithm: write from scratch first, then optimize
- Every ML model: implement in Python AND TypeScript
- Every DSA problem: brute force → better → optimal
- All code must be runnable (no half-broken snippets)
