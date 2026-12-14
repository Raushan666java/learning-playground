# Teaching Track — LLM Application Engineering

For Raushan. Backend-first (Laravel, 3 yrs), target: backend engineer who builds
and measures LLM systems. Companion to `placement/skill-roadmap.md`.

**Rule of the track: you write, I review.** No AI autocomplete on exercises.
Every exercise ends with a diff I can read and a test run I can verify.

---

## Lesson files (read in order)

| File | Module |
|---|---|
| `m01-python.md` | Python production-grade, Laravel translation |
| `m02-retrieval.md` | RAG retrieval: chunking, BM25, vectors, RRF, eval |
| `m03-llm-apis.md` | chat, streaming, tool calling, structured output, cost |
| `m04-agents.md` | state machines, guardrails, idempotency, termination, MCP |
| `m05-evaluation.md` | golden sets, LLM-as-judge, tracing, regression |
| `m06-system-design.md` | multi-tenant RAG at 50k PDFs / 500 users |
| `m07-dsa.md` | the 40-problem ticket, no AI |
| `m08-ship.md` | Docker, CI, deploy, monitor |

Each module ends in an exercise that is **yours**. The track is not read —
it is diffed.

---

## Modules (map to skill-roadmap items)

| # | Module | Lessons | Status |
|---|---|---|---|
| 1 | **Python, production-grade — for a Laravel dev** | mappings, typing, pytest, config | in progress |
| 2 | **Retrieval engineering** | corpus/chunking/BM25/vectors/hybrid/eval (retrieval-lab) | taught, exercise pending |
| 3 | **LLM APIs** | chat, streaming, tool calling, structured output, tokens/cost | pending |
| 4 | **Agent engineering** | loop, guardrails, idempotency, termination, cost | pending |
| 5 | **Evaluation** | golden sets, Recall@k/MRR, LLM-as-judge, regression | pending |
| 6 | **System design for LLM apps** | multi-tenant RAG, queues, caching, routing | pending |
| 7 | **DSA** | 40 problems, no AI | self-track |
| 8 | **Ship it** | Docker, CI, deploy, logs, uptime | pending |

---

## Module 1 — Python, production-grade (for a Laravel developer)

You already know everything Python is *doing*. What you are missing is
vocabulary and idiom. This module is a translation, not an introduction.

### Lesson 1.1 — The mental model

A Python project is a Laravel project with different names:

| Laravel | Python | Notes |
|---|---|---|
| composer.json | pyproject.toml | deps + project metadata |
| composer install | `pip install -e .` / `uv sync` | editable install |
| artisan serve | `uvicorn app:app --reload` | dev server |
| artisan tinker | `python -i` / `python -m ipdb` | REPL debugging |
| PSR-4 namespaces | packages + `__init__.py` | directories ARE namespaces |
| Eloquent models | SQLAlchemy / raw SQL / pydantic models | smaller apps: pydantic + SQL |
| routes/api.php | FastAPI decorators (`@app.get(...)`) | routing is code, not config |
| middleware | FastAPI `Depends()` | DI is the same idea |
| config/*.php + .env | pydantic-settings `.env` | typed config, validated at boot |
| PHPUnit | pytest | fixtures ≈ setUp; parametrize ≈ data providers |
| Collection::map | list comprehensions | `[f(x) for x in xs if p(x)]` |
| PHP type hints | typing + pydantic | stricter, checked by mypy/pyright |
| Str::/Arr:: helpers | standard library | `str`, `json`, `itertools` |

### Lesson 1.2 — The three production idioms that separate you from a script kiddie

**1. Type hints on every function. Public or not.**
Not decoration: a backend dev's edge in AI code is *interfaces*. An LLM
pipeline is a chain of functions; types are the contract between stages.
```python
def chunk_page(page: Page, max_chars: int = 1000) -> list[Chunk]: ...
```
The retrieval-lab code is full of them — read it as the reference style.

**2. pytest is the default, not the afterthought.**
Laravel instinct: test after. Python idiom: the test defines the contract, then
you write the function. Fixtures replace your `setUp()`, and
`@pytest.mark.parametrize` replaces data-provider arrays:
```python
@pytest.mark.parametrize("amount,gst", [(100, 18.0), (0, 0.0)])
def test_gst(amount: float, gst: float) -> None: ...
```

**3. Config is validated at boot, not read at call time.**
```python
from pydantic_settings import BaseSettings
class Settings(BaseSettings):
    database_url: str
    model: str = "gpt-4o-mini"
settings = Settings()  # crashes here, on deploy, not at 3am in a request
```
This is the guardrail-in-code instinct you already agreed on: bad config
should kill the process at startup, silently or not at all.

### Exercise 1 (your code, my review)

Write `teaching/exercises/ex01_gst.py` and `teaching/exercises/test_ex01_gst.py`.
No AI autocomplete. Type hints required. pytest required.

```
def gst_breakup(amount_inr: float, rate_percent: float) -> dict[str, float]:
    """Split GST into CGST + SGST halves, rounded to the paisa.

    Rules:
      - total tax = amount * rate_percent / 100, rounded half-up to 2 decimals
      - CGST = SGST = total / 2, each rounded half-up to 2 decimals
      - CGST + SGST must equal the rounded total (adjust one paisa if needed)
      - amount < 0 or rate < 0 -> ValueError
    """
```

Tests you must include (write the values yourself, that's the exercise):
1. 1000 @ 18% → total 180.00, cgst 90.00, sgst 90.00
2. an amount whose half lands on .005 — prove your rounding handles it
3. negative amount raises ValueError
4. rate 0 → all zeros

Use `decimal.Decimal`, not floats — money in floats is a bug you should be able
to explain (0.1 + 0.2 != 0.3). Run `python -m pytest teaching/exercises -q`,
then show me the diff.

---

## Module 2 — Retrieval (taught, artifact pending)

Taught in `09-projects/retrieval-lab/` — README there is the lesson. The
outstanding exercise is **yours to write**: fix the failing question
("Is a personalised item returnable?") via query expansion or a reranker,
measure before/after, add a test that fails today.

---

## Progress log

| Date | Lesson | Outcome |
|---|---|---|
| 2026-11-17 | M1 L1.1–1.2 taught, Exercise 1 assigned | awaiting your diff |
| 2026-11-12 | M2 retrieval lab taught, exercise assigned | awaiting your fix |
