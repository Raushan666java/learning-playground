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

## How to Use

1. Clone → `cd learning-playground`
2. Start each day: copy `tracker/daily-log-template.md` → `journals/YYYY-MM-DD.md`
3. Update `tracker/progress-tracker.md` as you complete chapters
4. Run `powershell -File tracker/stats.ps1` to see progress dashboard
5. End each week with `tracker/weekly-review.md`

## Quick Start

```powershell
# View your stats
powershell -File tracker/stats.ps1

# Start today's log
cp tracker/daily-log-template.md journals/2026-07-20.md
# Then edit journals/2026-07-20.md
```

## Repo Rules

- Every algorithm: write from scratch first, then optimize
- Every ML model: implement in Python AND TypeScript
- Every DSA problem: brute force → better → optimal
- All code must be runnable (no half-broken snippets)
