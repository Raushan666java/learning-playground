# Learning Methods — Practical Implementation

Every method from the **Learning How to Learn** course, implemented as usable tools.

## Tools

| File | Method | What It Does |
|------|--------|-------------|
| `ooda-loop.md` | OODA Loop | Decision-making framework when stuck |
| `active-recall.md` | Active Recall | Blank page method template |
| `spaced-repetition.ts` | SM-2 Algorithm | Anki-style spaced repetition scheduler |
| `pomodoro.md` | Pomodoro 2.0 | Task-specific focus timer templates |
| `sq3r.md` | SQ3R Method | Active reading template |
| `feynman.md` | Feynman Technique | Explain it simply, find gaps |
| `3-pass-method.md` | 3-Pass DSA | Problem-solving framework |
| `spiral-learning.md` | Spiral Learning | Layer-by-layer mastery |
| `deep-work-log.md` | Deep Work | Focus session tracker |
| `sprint-planner.md` | 30-Day Sprint | 3-phase sprint planner |
| `energy-scheduler.md` | Energy Management | Map tasks to energy levels |
| `learning-dashboard.ts` | All-in-One Dashboard | Daily/Weekly stats, streak, progress |

## How to Use Daily

```
Morning:    sq3r.md + feynman.md (for new concepts)
            spiral-learning.md (plan the layer)

Afternoon:  pomodoro.md (run focus sessions)
            deep-work-log.md (track deep work)
            3-pass-method.md (DSA problems)

Evening:    active-recall.md (test retention)
            spaced-repetition.ts (review cards)
            ooda-loop.md (if stuck)

End:        learning-dashboard.ts (view stats)
            journals/YYYY-MM-DD.md (daily log)
```

## Run Commands

```bash
# View learning dashboard
npx ts-node learning-methods/learning-dashboard.ts

# Run spaced repetition
npx ts-node learning-methods/spaced-repetition.ts
```

## Weekly

```
Sunday: sprint-planner.md (plan next week)
        energy-scheduler.md (adjust schedule)
        tracker/weekly-review.md (reflect)
```
