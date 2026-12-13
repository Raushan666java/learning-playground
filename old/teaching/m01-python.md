# Module 1 — Python, production-grade (for a Laravel developer)

Goal: write Python that a team would accept in review. Not scripts — systems.

---

## 1.1 The environment, once, properly

```bash
python -m venv .venv                 # like a project-local PHP runtime
.venv\Scripts\activate               # Windows
pip install -e ".[dev]"              # editable install + dev extras
```

Every project has a `pyproject.toml` (the composer.json). Dev deps live in an
extra: pytest, mypy, ruff. One interpreter per project. Never global pip.

## 1.2 The translation table

| Laravel | Python | Notes |
|---|---|---|
| composer.json | pyproject.toml | deps + metadata |
| PSR-4 | packages + `__init__.py` | directories ARE namespaces |
| Eloquent | SQLAlchemy / pydantic + SQL | small services: pydantic + SQL |
| routes/api.php | FastAPI decorators | routing is code |
| middleware | FastAPI `Depends()` | DI per-endpoint |
| config + .env | pydantic-settings | validated at boot |
| PHPUnit | pytest | fixtures, parametrize |
| Collections | comprehensions | `[f(x) for x in xs if p(x)]` |
| Str::/Arr:: | stdlib | `str`, `json`, `itertools`, `pathlib` |

## 1.3 Idioms that mark production code

**Type hints everywhere.** Types are the contract between pipeline stages.

**dataclasses for records, enums for state.**
```python
from dataclasses import dataclass
from enum import Enum

class State(Enum):
    NEW = "new"
    QUALIFIED = "qualified"

@dataclass(frozen=True)
class Call:
    call_id: str
    state: State
```
Frozen dataclass ≈ an immutable value object. You already know why that matters.

**Exceptions are control flow, not errors-as-strings.** Laravel: you catch in
the handler middleware. Python: raise specific exceptions, catch specifically,
never bare `except:`. A bare except is a swallow — the bug survives and moves.

**Comprehensions over loops** when the intent is "transform + filter":
```python
active = [c for c in calls if c.state is not State.NEW]
```

**`pathlib` over string concatenation:** `Path("data") / "docs" / f"{doc_id}.pdf"`.

**Money and floats don't mix.** `0.1 + 0.2 == 0.30000000000000004` — binary
floating point cannot represent most decimals. Use `decimal.Decimal` for any
amount; do the rounding explicitly (`ROUND_HALF_UP`), and never mix float
arithmetic into it.

## 1.4 pytest, properly

```python
import pytest
from ex01_gst import gst_breakup

def test_simple() -> None:
    assert gst_breakup(1000.0, 18.0) == {"total": 180.00, "cgst": 90.00, "sgst": 90.00}

@pytest.mark.parametrize("amount,expected", [(100.0, 18.0), (0.0, 0.0)])
def test_amounts(amount: float, expected: float) -> None:
    assert gst_breakup(amount, 18.0)["total"] == expected

def test_negative_raises() -> None:
    with pytest.raises(ValueError):
        gst_breakup(-1.0, 18.0)
```

- The test file is the contract. Write it first when unsure.
- `parametrize` = data providers. One test, many cases, each counted.
- `pytest.raises` = expectException, but scoped.

## 1.5 Config at boot

```python
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    database_url: str
    openai_api_key: str
    model: str = "gpt-4o-mini"

settings = Settings()   # crashes at import time if config is wrong
```

Rule: bad config kills the process at startup, loudly, or not at all. Same
instinct as guardrails-in-code: the runtime is not a place to discover typos.

## Exercises

**Exercise 1 (assigned):** `teaching/exercises/ex01_gst.py` — see syllabus.
**Exercise 2:** rewrite any one module of your PHP backend in Python with
pydantic models + pytest. Pick the smallest service you own.
