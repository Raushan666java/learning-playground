# Python — Complete Interview Book (End to End)

Everything asked about Python at 0-2 YOE, from basics to advanced. TCS, Infosys, Wipro, Accenture, Cognizant ask the first 6 chapters; product companies (Google, Amazon, Microsoft) dig into chapters 6-10.

---

## Chapter 1 — Data Types & Core Semantics

### Q1. Mutable vs immutable types?
- **Mutable:** list, dict, set, bytearray — can be changed in place (`lst[0] = 5`).
- **Immutable:** int, float, str, tuple, frozenset, bytes — every "change" creates a new object.

> Interview trap: tuple is immutable, but `t = ([1], 2)` — the list inside CAN be mutated. Tuples are immutable *containers*, not necessarily immutable contents.

### Q2. List vs tuple vs set vs dict (with complexity)?

| Type | Ordered | Duplicates | Indexing | Use for |
|---|---|---|---|---|
| list | yes | yes | `O(1)` | sequences, dynamic arrays |
| tuple | yes | yes | `O(1)` | fixed records, dict keys |
| set | no | no | hash `O(1)` membership | dedup, `in` checks |
| dict | insertion-ordered (3.7+) | keys unique | hash `O(1)` | key→value lookup |

### Q3. `==` vs `is`?
- `==` compares VALUES (`__eq__`).
- `is` compares IDENTITY (same object).
- Trap: `a = 256; b = 256; a is b → True` (small-int cache), but `a = 257; b = 257; a is b → False`.

### Q4. Deep copy vs shallow copy?
- `copy.copy(x)` — copies the top object; nested objects are SHARED.
- `copy.deepcopy(x)` — recursively copies everything.
- `list2 = list1` — no copy at all, both names point to the SAME list.

### Q5. String immutability consequences?
`"a" + "b"` creates a new string. Joining in a loop is `O(n²)`. **Fix:** `"".join(parts)` builds once.

### Q6. What is `None`?
A singleton object (`NoneType`) meaning "no value". Check with `x is None`, NEVER `x == None`.

---

## Chapter 2 — Comprehensions, Functions, Closures

### Q7. List/dict/set comprehensions and generator expressions
```python
squares = [x * x for x in range(10) if x % 2 == 0]   # list: eager
squares_gen = (x * x for x in range(10))              # generator: lazy
d = {k: v for k, v in [("a", 1), ("b", 2)]}           # dict
s = {x % 3 for x in range(10)}                        # set
```

### Q8. `*args`, `**kwargs`, and unpacking
```python
def f(*args, **kwargs):      # args=tuple, kwargs=dict
    ...
a, b, *rest = [1, 2, 3, 4]   # rest == [3, 4]
def g(a, b): ...
g(**{"a": 1, "b": 2})        # keyword unpack
```

### Q9. Closures & `nonlocal`
```python
def counter():
    count = 0
    def inc():                 # closure captures `count`
        nonlocal count         # required to REBIND the outer var
        count += 1
        return count
    return inc
```

### Q10. Default argument trap
```python
def append(x, lst=[]):   # BAD: default list created ONCE, shared
    lst.append(x); return lst
append(1); append(2)     # -> [1, 2]!
```
**Fix:** `def append(x, lst=None): lst = lst if lst is not None else []`.

### Q11. Lambda vs def? When lambdas?
Lambdas are anonymous single-expression functions — fine for `sorted(key=...)`, `filter`, `map`. Never for logic you'd test. `sorted(names, key=lambda s: len(s))`.

### Q12. `map`, `filter`, `reduce`, `zip`, `enumerate`
```python
list(map(str.upper, ["a", "b"]))          # ['A', 'B']
list(filter(lambda x: x > 0, [-1, 2, 3])) # [2, 3]
from functools import reduce
reduce(lambda a, b: a + b, [1, 2, 3])     # 6
list(zip([1, 2], ["a", "b"]))             # [(1,'a'),(2,'b')]
list(enumerate(["x", "y"], start=1))      # [(1,'x'),(2,'y')]
```

---

## Chapter 3 — Generators, Iterators, Iterables

### Q13. Iterable vs iterator vs generator?
- **Iterable:** has `__iter__` (list, dict, str, file) — can be looped.
- **Iterator:** has `__next__`, single-pass, remembers position.
- **Generator:** iterator produced by a function with `yield` — LAZY.
- `iter(iterable)` → iterator; `next(iter)` → next value or `StopIteration`.

### Q14. Why generators? Memory!
Reading a 10 GB file: list comprehension loads 10 GB; generator yields one line at a time.

```python
def lines(path):
    with open(path) as f:
        for line in f:
            yield line.rstrip()
```

### Q15. `yield from`
Delegates to a sub-iterator: `yield from subgen()` flattens nested generators.

### Q16. `send()`, `throw()`, `close()` on generators
`gen.send(value)` resumes the generator passing a value into the `yield` expression — used for coroutines (pre-`async` era).

---

## Chapter 4 — Decorators & Context Managers

### Q17. What is a decorator?
A callable that takes a function and returns a wrapped function — adds behavior without changing source.

```python
import functools, time

def timer(f):
    @functools.wraps(f)                 # preserves __name__, __doc__
    def wrapper(*args, **kwargs):
        t = time.perf_counter()
        result = f(*args, **kwargs)
        print(f"{f.__name__}: {time.perf_counter() - t:.4f}s")
        return result
    return wrapper

@timer
def slow(): time.sleep(0.1)
```

### Q18. Decorators with arguments (double-decorator pattern)
```python
def retry(times=3):
    def deco(f):
        @functools.wraps(f)
        def wrapper(*args, **kwargs):
            for _ in range(times - 1):
                try: return f(*args, **kwargs)
                except Exception: pass
            return f(*args, **kwargs)
        return wrapper
    return deco
```

### Q19. Class-based decorator
Implement `__call__` — lets you keep state (count calls, cache results).

### Q20. `@staticmethod` vs `@classmethod` vs instance method?
- **instance method:** takes `self`, accesses instance state.
- **classmethod:** takes `cls`, accesses class state; used for alternative constructors (`datetime.fromisoformat`).
- **staticmethod:** takes neither, pure utility (like a plain function namespaced in the class).

### Q21. Context manager — `with`
```python
class File:
    def __init__(self, name): self.name = name
    def __enter__(self): return open(self.name)      # returned to `as`
    def __exit__(self, exc_type, exc, tb):
        # cleanup ALWAYS runs, even on exception; return True to suppress
        ...
```

### Q22. `@contextmanager` one-liner version
```python
from contextlib import contextmanager

@contextmanager
def open_file(name):
    f = open(name)
    try:
        yield f
    finally:
        f.close()
```
Use: lock acquisition, DB session, redirect stdout, temporary directory.

---

## Chapter 5 — OOP Essentials in Python

### Q23. Four pillars (fast recap)
Encapsulation (private by convention `_x`, name-mangling `__x`), Abstraction (ABCs), Inheritance, Polymorphism (duck typing).

### Q24. MRO — Method Resolution Order
`C.mro()` — C3 linearization. Diamond problem (`class D(B, C)`) resolved by depth-first, left-to-right, respecting that a superclass always appears after its subclasses.

```python
class A: pass
class B(A): pass
class C(A): pass
class D(B, C): pass
# D.mro() = [D, B, C, A, object]
```

### Q25. `super()` — cooperative multiple inheritance
`super().method()` continues the MRO chain — with MI it does NOT just call the parent; it calls the NEXT class in MRO. Pass `super().__init__()` correctly or MI silently skips initializers.

### Q26. `__slots__`?
`__slots__ = ("x", "y")` replaces `__dict__` with fixed descriptors — saves ~40% memory per instance, blocks adding new attributes. For millions of objects (Pandas rows, ML features).

### Q27. Key dunder methods table

| Dunder | Purpose |
|---|---|
| `__init__` | constructor |
| `__repr__` / `__str__` | developer / user string |
| `__eq__`, `__lt__`, `__hash__` | comparison & hashing |
| `__len__`, `__getitem__`, `__iter__` | sequence protocol |
| `__call__` | make instance callable |
| `__enter__` / `__exit__` | context manager |
| `__getattr__` / `__setattr__` | attribute interception |

**Golden rule:** if you define `__eq__`, define `__hash__` (or set `__hash__ = None`). Mutating an object used as a dict key corrupts the hash table.

### Q28. Dataclasses
```python
from dataclasses import dataclass

@dataclass(frozen=True)   # frozen = immutable + hashable
class Point:
    x: float
    y: float
```
Free `__init__`, `__repr__`, `__eq__` — "namedtuple with full power". Use for configs, DTOs, feature records.

---

## Chapter 6 — Memory Management

### Q29. How does Python manage memory?
Reference counting + generational GC. Every object has a refcount; reaching 0 frees immediately. GC (generations 0/1/2) runs periodically to break **circular references** (`a.b = b; b.a = a`).

### Q30. GIL — what exactly is it?
CPython's Global Interpreter Lock — one thread runs Python bytecode at a time. 
- **I/O-bound** (network, files, DB): threads work fine (GIL released during I/O waits).
- **CPU-bound** (math, loops): threads serialize → use `multiprocessing` or NumPy (releases GIL in C).

### Q31. Garbage collection generations?
Objects start in gen 0; survive a collection → promoted to gen 1, then 2. Frequent small collections in gen 0, rare full sweeps in gen 2 — amortized O(1).

### Q32. Memory errors & leaks
- `MemoryError` — no more RAM.
- "Leaks" in Python = accidentally holding references (global caches, closure captures, unclosed files, cyclic graphs not collected).
- `tracemalloc` and `weakref` are your tools.

---

## Chapter 7 — Concurrency & Parallelism

### Q33. Thread vs process vs asyncio — decision matrix

| | Threads | Processes | asyncio |
|---|---|---|---|
| Unit | thread (shared memory) | process (own memory) | single thread, event loop |
| Best for | I/O-bound, small scale | CPU-bound | I/O-bound, many connections |
| Gotcha | GIL, race conditions | IPC complexity | single event loop |
| Start | `threading.Thread` | `multiprocessing.Process` | `asyncio.create_task` |

### Q34. Race conditions & locks
```python
import threading
lock = threading.Lock()

def withdraw(amount):
    with lock:                      # critical section
        balance -= amount
```
Always use `with lock:` — forgetting one unlock deadlocks or corrupts.

### Q35. `ThreadPoolExecutor` / `ProcessPoolExecutor`
```python
from concurrent.futures import ThreadPoolExecutor

with ThreadPoolExecutor(max_workers=8) as ex:
    results = list(ex.map(fetch_url, urls))   # order preserved
```

### Q36. asyncio — how it works
`async def` = coroutine. `await` suspends the current task and lets the event loop run other tasks. One thread juggles thousands of I/O operations. `asyncio.gather()` for fan-out, `asyncio.timeout()` for deadlines.

```python
import asyncio

async def fetch(name, delay):
    await asyncio.sleep(delay)
    return name

async def main():
    results = await asyncio.gather(fetch("a", 0.1), fetch("b", 0.2))
    return results

print(asyncio.run(main()))
```

### Q37. When would you NOT use asyncio?
CPU-bound work blocks the event loop (a loop running 10 s blocks ALL tasks). Mix with `loop.run_in_executor` to offload to threads/processes.

---

## Chapter 8 — Error Handling

### Q38. try/except/else/finally — full picture
```python
try:
    risky()        # runs first
except ValueError as e:   # specific first!
    handle(e)
except Exception:
    log("unexpected")     # NEVER bare except: unless re-raising
else:
    print("no error")     # runs only on success
finally:
    cleanup()             # ALWAYS runs (even on return/raise)
```

### Q39. Raising and chaining
- `raise` re-raises current exception (preserves traceback).
- `raise X from cause` — explicit exception chaining.
- `except (A, B)` — multiple types.
- Never `except:` alone — it hides `KeyboardInterrupt`, `SystemExit`, `MemoryError`.

### Q40. Custom exceptions
```python
class InsufficientFundsError(ValueError):
    pass
```
One hierarchy per library (`class APIError(Exception)` with subclasses) — lets callers catch precisely.

### Q41. Best practices
Fail fast, validate inputs (`raise ValueError`), log with context, wrap only when adding context (`raise APIError(...) from e`), and let framework boundaries decide what's caught.

---

## Chapter 9 — Files, Modules, Packaging

### Q42. Reading/writing patterns
```python
with open("f.txt", encoding="utf-8") as f:     # ALWAYS encoding, ALWAYS with
    for line in f: ...                          # lazy line reading

import csv, json
with open("d.json") as f: data = json.load(f)
```
`r`/`w`/`a`/`r+`, and `b` for binary. `Path("dir") / "file.txt"` (pathlib) everywhere.

### Q43. `__name__ == "__main__"`?
Runs code only when executed directly, not when imported. Module script vs library duality.

### Q44. `if TYPE_CHECKING` and circular imports
Type-checking-only imports avoid runtime circular imports: `from typing import TYPE_CHECKING; if TYPE_CHECKING: from x import Y`.

### Q45. venv / pip / requirements
`python -m venv .venv`, `pip freeze > requirements.txt`. Pin versions (`requests==2.31.0`), separate dev deps.

---

## Chapter 10 — Advanced / Product-Company

### Q46. `functools.lru_cache` — memoization
```python
@lru_cache(maxsize=128)
def fib(n): ...
```
Transparent caching for pure functions — DP made trivial. Also `functools.cache`, `functools.cached_property`.

### Q47. `typing` — when and how?
Type hints for contracts, autocomplete, and catching bugs (mypy/pyright). `Optional[str]`, `list[int]`, `dict[str, int]`, `Callable[[int], str]`, `Literal["a", "b"]`, `TypeVar` for generics, `Protocol` for structural typing.

### Q48. `functools.partial`?
Fix a subset of args now, call later: `fetch = partial(requests.get, timeout=5)`.

### Q49. Walrus operator `:=`
Assignment inside expression: `while (chunk := f.read(1024)): process(chunk)`.

### Q50. `match` statement (3.10+)
Structural pattern matching — destructure, guard, and dispatch on shapes without if-chains.

### Q51. String formatting: `%`, `.format`, f-strings
f-strings are fastest and most readable: `f"{price:,.2f}"`, `f"{user!r}"`, nested `f"{scale:{width}}"`.

### Q52. Performance checklist
- Use built-ins (`sum`, `collections.Counter`) — C speed.
- Replace loops with comprehensions (faster bytecode).
- `set`/`dict` for membership, never lists.
- Avoid `len` in loops when possible; preallocate lists.
- Profile first (`cProfile`), optimize second — never guess.

### Q53. Python vs JavaScript vs Java (quick matrix)
| | Python | Java | JS |
|---|---|---|---|
| Typing | dynamic (hints optional) | static (compile-time) | dynamic (JIT) |
| Runtime | interpreted (CPython) | JVM | V8 |
| Concurrency | GIL threads / asyncio | threads (real) | event loop |
| OOP | everything is object, duck typing | class-only | prototype-based |
| Used for | AI/ML, scripting, backend | enterprise, Android, big data | frontend, full-stack, Node |

---

## Final 60-second Recap (memory anchor)

```
Mutables: list dict set | Immutables: int str tuple frozenset
Generators: lazy, yield, one-pass
Decorators: wrap behavior, functools.wraps
GIL: 1 thread runs bytecode → I/O threads OK, CPU → multiprocessing
Memory: refcount + generational GC, circular refs
Context manager: __enter__/__exit__, with
MRO: C3 linearization, super() continues the chain
asyncio: single-thread event loop, await suspends
```
