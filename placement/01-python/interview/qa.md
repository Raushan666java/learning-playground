# Python — Interview Q&A

## Q1: How does Python differ from Java or C++?
**A**: Python is dynamically typed and interpreted, enabling faster development but slower execution than compiled languages like C++ or Java. It uses indentation for blocks instead of braces, has first-class functions, and relies on the GIL for thread safety instead of true parallelism.

## Q2: What is the Global Interpreter Lock (GIL)?
**A**: The GIL is a mutex in CPython that prevents multiple threads from executing Python bytecode simultaneously. It simplifies memory management but limits CPU-bound multi-threading—use multiprocessing or asyncio for parallel execution instead.

## Q3: Explain Python decorators with an example.
**A**: A decorator is a function that wraps another function to extend its behavior. For example, `@timer` measures execution time by defining a wrapper that calls `time.time()` before and after the target function, then prints the elapsed time.

## Q4: What's the difference between `__str__` and `__repr__`?
**A**: `__repr__` returns an unambiguous string representation meant for developers (ideally eval-able), while `__str__` returns a readable string for end users. If only `__repr__` is defined, it's used as fallback for `__str__`.

## Q5: How does async/await work in Python?
**A**: `async def` defines a coroutine that can suspend execution using `await` to yield control to the event loop. The event loop (like `asyncio.run()`) schedules coroutines cooperatively, enabling concurrent I/O without threads.

## Q6: What are Python generators and when would you use them?
**A**: Generators are functions with `yield` that produce a sequence lazily, computing values on demand. They're memory-efficient for large datasets—for example, reading a file line by line without loading the whole file into memory.

## Q7: Explain `*args` and `**kwargs`.
**A**: `*args` captures extra positional arguments as a tuple, and `**kwargs` captures extra keyword arguments as a dictionary. They're used for flexible function signatures, like wrapper decorators or forwarding arguments to child functions.

## Q8: What's the difference between a list and a tuple?
**A**: Lists are mutable (can be changed), use `[]`, and support item assignment. Tuples are immutable (cannot be changed), use `()`, and are hashable if all elements are hashable—making them usable as dictionary keys.

## Q9: How does Python manage memory?
**A**: Python uses reference counting and a generational garbage collector (GC). Each object tracks how many references point to it; when the count hits zero, memory is freed. The GC handles circular references that reference counting misses.

## Q10: What are context managers and how do you create one?
**A**: Context managers handle setup and teardown using the `with` statement—like opening a file that auto-closes on exit. You create one by implementing `__enter__` and `__exit__` methods on a class, or by using `@contextmanager` from `contextlib` with a generator.

## Q11: Mutable vs immutable — the 30-second answer plus the gotcha
Immutable: `int`, `str`, `tuple`, `frozenset` — any operation returns a new object. Mutable: `list`, `dict`, `set`, custom objects. The gotcha: a **tuple containing a list is technically mutable** (`t[0].append(1)` works) — so `hash(tuple)` fails if any element is unhashable. Also: **default args** `def f(items=[])` persist across calls — a classic bug; use `None` + fresh list.

## Q12: What is the difference between `is`, `==`, and `is not`?
`==` compares **values** (`1 == 1.0` is True). `is` compares **identity** (same object). CPython interns small ints (-5..256) and some strings, so `100 is 100` may be True, but `1000 is 1000` is unpredictable — never use `is` for values. Idiom: `x is None` for singletons (correct), `==` for everything data-like.

## Q13: Explain generator vs list comprehension and when each — memory is the keyword
A list comprehension builds the whole list in memory: `[x**2 for x in range(1_000_000)]`. A generator expression is lazy: `(x**2 for x in range(1_000_000))` — one value at a time. Use generators for streaming (reading a huge file), pipelines, infinite sequences. Interview pick: "compute the sum of squares of 10^9 ints without storing them → generator expression + `sum()`."

## Q14: What is Python's `__slots__` and why use it?
`__slots__` replaces the instance `__dict__` with fixed attributes:

```python
class Point:
    __slots__ = ('x', 'y')   # no __dict__ → less memory, faster attr access
    def __init__(self, x, y): self.x, self.y = x, y
```

Use when you create **millions of small objects** (e.g., points, tree nodes in ML/data code). Cost: no arbitrary new attributes, no easy pickling without `__dict__`. In interviews, say "saves ~a chunk of memory per object by dropping `__dict__`."

## Q15: What is Method Resolution Order (MRO) and why can it surprise you?
MRO is the order Python searches classes for a method (C3 linearization). Super's diamond surprises:

```python
class A: def m(self): print('A')
class B(A): pass
class C(A): pass
class D(B, C): pass
D().m()          # A.m — but order is D → B → C → A
print(D.__mro__) # (<D>, <B>, <C>, <A>, <object>)
```

Use `super()` **without arguments** in cooperative multiple inheritance (it follows MRO). The trick question: "which `m` runs with MRO"? Trace `__mro__`.

## Q16: What is duck typing — and how does it conflict with type hints?
"If it walks like a duck and quacks like a duck, treat it as a duck": objects are judged by interface, not class:

```python
def process(obj): return obj.process()   # any object with process()
```

This powers flexibility (files, StringIO, sockets all support `.read()`). Type hints + `Protocol` (structural typing) reconcile this: `class Readable(Protocol): def read(self) -> str: ...` — static checkers accept any object with `read()`. Duck typing keeps Python agile; protocols bring back safety.

## Q17: What is the Python GIL really — and the one detail most candidates miss
The GIL serializes **bytecode execution** in CPython — only one thread runs Python code at a time (per interpreter), even on multi-core. The important caveat most candidates miss: **I/O operations and many C extensions release the GIL**, so I/O-bound threads *do* make progress concurrently, and NumPy-heavy work parallelizes across threads. CPU-bound pure-Python work needs `multiprocessing` (separate interpreters, each its own GIL).

## Q18: What is the difference between `deepcopy` and `copy`, and the cost
`copy` (shallow) copies the container but **shares** nested objects; `deepcopy` clones everything recursively (honors `__deepcopy__`, memoizes to handle cycles).

```python
import copy
a = [[1, 2], [3, 4]]
b = copy.copy(a);  b[0].append(99)      # a is ALSO mutated
c = copy.deepcopy(a); c[0].append(5)    # a untouched
```

The cost: deepcopy can be slow and recurse on huge/cyclic structures — know when shallow is the correct, fast choice (e.g., copying a dict of primitives).

## Q19: How do you design an efficient cache in Python?
Beyond `functools.lru_cache`, the senior answer:
```python
from functools import lru_cache
@lru_cache(maxsize=128)      # memoization for pure functions
def fib(n): ...

# manual TTL cache (thread-safe enough)
import time, threading
class TTLCache:
    def __init__(self, expire_s=60): self._d, self._e, self._ttl = {}, {}, expire_s
    def get(self, k):
        v = self._d.get(k)
        return v if v is not None and time.monotonic() - self._e[k] < self._ttl else None
    def set(self, k, v): self._d[k], self._e[k] = v, time.monotonic()
```
Say: "lru_cache for pure deterministic functions; TTL cache (or Redis) for cross-process data; always think about invalidation!" — you get instant credit for mentioning invalidation.

## Q20: `staticmethod` vs `classmethod` vs instance method — one table
| Kind | First arg | Use |
|---|---|---|
| instance def f(self) | self | normal behavior, needs instance state |
| classmethod `@classmethod def f(cls)` | the class | factory constructors (`dict.fromkeys`, `Date.fromisoformat`), polymorphic class behaviors, track subclass |
| staticmethod `@staticmethod def f()` | none | pure helpers; no self/class needed |

Trick: a classmethod can be overridden to behave differently per subclass (used by serializers/factories); a staticmethod cannot access the class.

## Q21: What is the difference between `list`, `tuple`, `set`, `frozenset`, `dict` (memory & use)?
- `list`: ordered, mutable, O(n) search — general sequences.
- `tuple`: ordered, immutable, O(n) search, hashable-when-pure — fixed records, dict keys, faster.
- `set`: unordered, unique, O(1) membership — dedup, intersect/union.
- `frozenset`: immutable set — hashable, used as keys/nested.
- `dict`: key→value, O(1) lookup — the workhorse; order preserved (insertion order since 3.7 internally).

## Q22: What are `@dataclass` and when do they replace boilerplate?
```python
from dataclasses import dataclass, field
@dataclass(frozen=True)
class Config:
    host: str
    port: int = 8080
    tags: list[str] = field(default_factory=list)   # avoid mutable default bug
```
Auto-generates `__init__`, `__repr__`, `__eq__`; `frozen=True` gives immutability + hashability (with `eq=False` caveats). Use for DTOs, configs, ML feature vectors. Compare: namedtuple (immutable, lightweight) vs NamedTuple (typed) vs dataclass (richest, mutable-by-default).

## Q23: What is the `typing` module useful for in interviews (list[str] vs List[str])?
Python 3.9+ prefers builtin generics: `list[str]`, `dict[str, int]`, `tuple[int, ...]` — no `typing.List` import. `Union[int, str]` → `int | str` (3.10+). Worth naming: `Optional[int]` = `int | None`, `Literal['on','off']`, `TypedDict` for structured dicts, `Protocol` for duck typing, `TypeVar` for generics. Say: "hints are static-checking only — runtime ignores them (except `@dataclass` + some libs)."

## Q24: How does Python differ in performance for the same logic as C — and what's the escape hatch?
Pure Python is interpreted (bytecode) + dynamic dispatch → 10-100× slower than C loops. Escapes: (1) vectorize with NumPy (C loops, releases GIL), (2) Numba JIT, (3) Cython, (4) CPython C API modules (like Rust's PyO3), (5) asyncio/threads to hide I/O latency. Interview expectation: know *why* (dynamic typing, per-op dispatch, refcounting) and the standard vectorization answer.

---

## Common Mistakes (what candidates actually miss)
1. **Mutable default args** (`def f(x=[])`) — shared state across calls; use `None`.
2. **`is` for value comparison** — only for singletons (`None`); use `==` for numbers/strings.
3. **Forgetting `super().__init__` in inheritance** — the base isn't initialized, silent bugs.
4. **Believing threads parallelize CPU work** — GIL; reach for multiprocessing.
5. **`dict` iteration while mutating** — runtime error; collect keys first.
6. **No exception handling around `int()`**, file reads, or API calls — assume bad data.
7. **Copying big lists unprefixed** — `new = old[:]` shallow; `deepcopy` is expensive — say which you need.
8. **Not knowing generator/streaming for large data** — memory blowup on big files.

---

## Chapter Quiz (5 MCQ)

1. Which of these is immutable?
   a) list  b) tuple  c) dict  d) set
   **Answer: b**

2. `import copy; b = copy.copy(a)` produces:
   a) a deep clone  b) a shallow copy sharing nested objects  c) a new empty object  d) an error
   **Answer: b**

3. Which declares a cache for a pure function?
   a) `@lru_cache`  b) `@cached_property`  c) `@cache_to_disk`  d) `@staticmethod`
   **Answer: a**

4. `@classmethod` receives as its first argument:
   a) self (instance)  b) cls (class)  c) nothing  d) the module
   **Answer: b**

5. Pure-Python CPU-bound work parallelizes across cores best with:
   a) threads  b) multiprocessing  c) async  d) decorators
   **Answer: b**

---

## Next
Pair this with the deep build-out in `01-python/interview/concurrency-qa.md` (24 Q&As, semaphores, pools, rate-limiters) for the full Python placement package.
