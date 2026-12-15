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
Pure Python is interpreted (bytecode) + dynamic dispatch → 10-100x slower than C loops. Escapes: (1) vectorize with NumPy (C loops, releases GIL), (2) Numba JIT, (3) Cython, (4) CPython C API modules (like Rust's PyO3), (5) asyncio/threads to hide I/O latency. Interview expectation: know *why* (dynamic typing, per-op dispatch, refcounting) and the standard vectorization answer.

## Q25: Explain `map`, `filter`, and `reduce` with practical examples
`map(func, iterable)` applies a function to every element, returning an iterator. `filter(func, iterable)` keeps elements where the function returns True. `reduce(func, iterable)` cumulatively applies a binary function to collapse to a single value. In modern Python, prefer list comprehensions for map/filter; reduce lives in `functools`.

```python
from functools import reduce

# map: double every number
list(map(lambda x: x * 2, [1, 2, 3]))      # [2, 4, 6]
[x * 2 for x in [1, 2, 3]]                  # same, more Pythonic

# filter: keep evens
list(filter(lambda x: x % 2 == 0, range(10)))  # [0, 2, 4, 6, 8]
[x for x in range(10) if x % 2 == 0]            # same

# reduce: compute factorial
reduce(lambda a, b: a * b, range(1, 6))    # 120 (5!)
```

Interview tip: know that map/filter return lazy iterators in Python 3 (not lists like Python 2), so wrapping in `list()` forces evaluation.

## Q26: What are list comprehensions vs generator expressions vs dict/set comprehensions?
List comp builds entire list in memory: `[x**2 for x in range(n)]`. Generator comp is lazy: `(x**2 for x in range(n))`. Dict comp: `{k: v for k, v in items}`. Set comp: `{x for x in items}`. Key difference: list comp uses `[]`, generator uses `()`. Generator is preferred for large/streaming data (memory). List comp is preferred when you need indexing, `len()`, or multiple iterations.

```python
# Generator for memory-efficient processing
lines = (line.strip() for line in open("huge.log"))
errors = (line for line in lines if "ERROR" in line)
count = sum(1 for _ in errors)  # count without storing

# Dict comp for quick transforms
env = {k.upper(): v for k, v in os.environ.items()}
```

## Q27: Explain Python's memory management internals — reference counting, GC, and weak references
Every CPython object has a `ob_refcnt` field. When it hits zero, the object is freed immediately (no GC delay). The cyclic GC handles reference cycles (A → B → A) by generational collection: gen0 (new objects, collected frequently), gen1 (survived one collection), gen2 (long-lived, collected rarely). Use `gc.get_threshold()` and `gc.collect()` to inspect. `weakref` creates references that don't increase the refcount — perfect for caches that should not prevent garbage collection.

```python
import weakref, sys

class ExpensiveObject:
    def __del__(self):
        print("Cleaning up")

cache = {}
obj = ExpensiveObject()
cache["key"] = weakref.ref(obj)  # weak reference
print(sys.getrefcount(obj))      # shows refcount (includes temp arg)

del obj  # object freed (no strong refs remain)
```

## Q28: What are Python decorators with arguments and how do you chain them?
A decorator that takes arguments requires three levels of nesting: the outer function takes the argument and returns the actual decorator, which takes the function and returns the wrapper.

```python
import functools, time

def retry(max_attempts=3, delay=1):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if attempt == max_attempts:
                        raise
                    time.sleep(delay)
        return wrapper
    return decorator

@retry(max_attempts=5, delay=2)
def fetch_data(url):
    ...
```

Chaining: decorators apply bottom-up. `@A @B def f()` means `A(B(f))`. Order matters — `@login @rate_limit def endpoint()` means rate limit is checked before auth.

## Q29: How does Python handle exceptions — best practices and common patterns
Use specific exception types, not bare `except:`. Use `try/except/else/finally` as a complete pattern. The `else` block runs only if no exception occurred (clean separation). `finally` always runs (cleanup). Use `raise ... from e` to chain exceptions. Custom exceptions inherit from `Exception`.

```python
class ValidationError(Exception):
    pass

def process(data):
    try:
        result = transform(data)
    except TypeError as e:
        raise ValidationError(f"Bad input: {data}") from e
    except ValueError:
        return None        # specific handling
    else:
        save(result)       # only runs on success
    finally:
        log_attempt()      # always runs
```

`except Exception as e` is acceptable; `except:` (bare) catches SystemExit and KeyboardInterrupt — never use it. Use contextlib.suppress for intentional no-ops: `with suppress(FileNotFoundError): os.remove(path)`.

## Q30: What is Python's import system — modules, packages, and circular imports?
Python imports are executed as code: the module body runs top-to-bottom on first import. `import X` gives you `X` as a namespace. `from X import Y` puts `Y` in the current namespace. Circular imports happen when A imports B and B imports A — Python handles this partially (the partially initialized module is used), but it causes `ImportError`. Fixes: move shared code to a third module, use lazy imports inside functions, or restructure to break the cycle.

```python
# Circular import problem
# a.py imports b.py, b.py imports a.py

# Fix: lazy import inside function
def need_b():
    from b import something   # import at call time, not module load
    return something
```

`__init__.py` makes a directory a package (Python 3.3+ implicit namespace packages don't require it). `__all__` controls what `from package import *` exports.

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
9. **Using `map`/`filter` without knowing they return iterators** — surprise empty list if not consumed.
10. **Bare `except:` clause** — catches SystemExit and KeyboardInterrupt; always use `except Exception:`.
11. **Forgetting `functools.wraps` in decorators** — lose the original function's name, docstring, and signature.
12. **Confusing `__slots__` savings with general optimization** — only helps when creating millions of instances of the same class.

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

## Q31: What are descriptors and how does attribute access work in Python?
Descriptors are objects with `__get__`, `__set__`, or `__delete__` methods that customize attribute access. They power `property`, `classmethod`, `staticmethod`, and ORM field mapping. When you access `obj.attr`, Python checks: (1) `type(obj).__mro__` for a data descriptor (has `__set__`), (2) `obj.__dict__['attr']`, (3) `type(obj).__mro__` for a non-data descriptor. This is why `property` (a data descriptor) always wins over instance `__dict__`.

```python
class Validator:
    def __init__(self, min_val=0, max_val=100):
        self.min_val, self.max_val = min_val, max_val
    def __set_name__(self, owner, name):
        self.name = name
    def __get__(self, obj, objtype=None):
        if obj is None: return self
        return obj.__dict__.get(self.name, 0)
    def __set__(self, obj, value):
        if not self.min_val <= value <= self.max_val:
            raise ValueError(f"{self.name} must be {self.min_val}-{self.max_val}")
        obj.__dict__[self.name] = value

class Temperature:
    current = Validator(0, 100)
    def __init__(self, c): self.current = c

t = Temperature(25)
t.current = 150  # ValueError: current must be 0-100
```

## Q32: Explain Python's string interning and when it matters
CPython automatically interns (caches and deduplicates) small integers (-5 to 256) and strings that look like identifiers (letters, digits, underscores only). Interned objects share the same memory address, so `is` returns True. Non-interned strings (with special characters, long strings) are NOT guaranteed to be deduplicated. This is why `is` is unreliable for string comparison — always use `==`.

```python
# Interned (identifier-like)
a = "hello_world"
b = "hello_world"
print(a is b)   # True (interned)

# NOT interned (contains space)
a = "hello world"
b = "hello world"
print(a is b)   # False (not interned)

# Force interning
import sys
a = sys.intern("hello world")
b = sys.intern("hello world")
print(a is b)   # True

# Interning is useful for many repeated strings (symbol tables, parsers)
```

## Q33: What is the difference between `__init__` and `__new__`?
`__new__` creates the instance (called first, is a static method receiving the class). `__init__` initializes the instance (called second, receives `self`). `__new__` is rarely overridden — the main use case is subclassing immutable types (str, int, tuple, frozenset) where you must create the instance before `__init__` can modify it.

```python
class CachedInt(int):
    _cache = {}
    def __new__(cls, value):
        if value in cls._cache:
            return cls._cache[value]
        obj = super().__new__(cls, value)
        cls._cache[value] = obj
        return obj

a = CachedInt(42)
b = CachedInt(42)
print(a is b)  # True — same cached instance
```

## Q34: Explain Python's garbage collection in detail
CPython uses reference counting (primary) + generational cyclic GC (secondary). Reference counting: when `ob_refcnt` hits zero, the object is freed immediately. The GC handles reference cycles (A → B → A) that refcounting cannot detect. The GC runs in three generations: gen0 (new objects, checked frequently), gen1 (survived one collection), gen2 (long-lived, checked rarely). Use `gc.collect()` to force collection, `gc.get_objects()` to inspect, `gc.set_debug(gc.DEBUG_LEAK)` to find leaks. Disable the GC with `gc.disable()` for deterministic destruction (rarely needed).

```python
import gc

# Force collection and report
collected = gc.collect()
print(f"Collected {collected} objects")

# Disable GC (for performance-critical sections)
gc.disable()
# ... deterministic code ...
gc.enable()

# Find cycles
gc.set_debug(gc.DEBUG_SAVEALL)
gc.collect()
for obj in gc.garbage:
    print(type(obj), repr(obj)[:100])
```

## Q35: What is `functools.lru_cache` vs `functools.cache` and when to use each?
`lru_cache(maxsize=N)` is an LRU (Least Recently Used) memoization decorator: caches up to N results, evicts least recently used when full. `cache` (Python 3.9+) is an unbounded cache — never evicts, uses more memory. Use `lru_cache` for functions with bounded input ranges. Use `cache` for truly pure functions where you want all results kept (e.g., recursive Fibonacci called repeatedly with same args). Both require hashable arguments.

```python
from functools import lru_cache, cache

@lru_cache(maxsize=256)
def get_user(user_id: int) -> dict:
    return db.query(User).get(user_id)  # expensive DB call

@cache
def fibonacci(n: int) -> int:
    if n <= 1: return n
    return fibonacci(n - 1) + fibonacci(n - 2)

# Check cache stats
print(get_user.cache_info())  # hits, misses, maxsize, currsize
get_user.cache_clear()        # invalidate all cached results
```

## Q36: How does Python's `match` statement (3.10+) work with patterns?
The `match` statement performs structural pattern matching (like Rust's `match` or Haskell's case). It supports literal patterns, capture patterns, wildcard patterns, class patterns, mapping patterns, and guard clauses.

```python
def handle_command(command):
    match command:
        case {"action": "move", "direction": str(d), "speed": int(s)}:
            print(f"Moving {d} at speed {s}")
        case {"action": "attack", "target": str(t)} if t in valid_targets:
            print(f"Attacking {t}")
        case str() if len(command) > 100:
            print("Command too long")
        case _:
            print("Unknown command")

handle_command({"action": "move", "direction": "north", "speed": 5})
```

Interviews rarely ask about `match` specifically, but knowing it exists shows you keep up with modern Python.

## Q37: What are Python type hints — deep dive for interviews
Type hints are static annotations (no runtime enforcement). Use them for: IDE autocompletion, mypy/pyright static checking, documentation-as-code, and runtime tools like Pydantic that read annotations. Key advanced types:

```python
from typing import TypeVar, Protocol, overload, Literal, TypeGuard

T = TypeVar("T", int, float)

# Protocol: structural subtyping (duck typing with types)
class Renderable(Protocol):
    def render(self) -> str: ...

def display(obj: Renderable) -> str:  # accepts any object with render()
    return obj.render()

# Overload: multiple signatures for one function
@overload
def fetch(user_id: int) -> User: ...
@overload
def fetch(username: str) -> User | None: ...
def fetch(identifier):
    ...

# Literal: restrict to specific values
def set_mode(mode: Literal["read", "write", "append"]) -> None: ...

# TypeGuard: narrowing with runtime check
def is_string_list(val: list[object]) -> TypeGuard[list[str]]:
    return all(isinstance(x, str) for x in val)
```

## Q38: Explain Python's data model — how operators and special methods work
Python's operators dispatch to dunder methods: `a + b` calls `a.__add__(b)`, `a[b]` calls `a.__getitem__(b)`, `len(a)` calls `a.__len__()`. This is the "data model" — making custom objects behave like built-in types. Key methods: `__hash__` + `__eq__` (dict keys, sets), `__iter__` + `__next__` (iteration), `__enter__` + `__exit__` (context managers), `__call__` (callable objects), `__getattr__` + `__getattribute__` (attribute access), `__format__` (f-strings, format()).

```python
class Vector:
    def __init__(self, x, y):
        self.x, self.y = x, y
    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)
    def __mul__(self, scalar):
        return Vector(self.x * scalar, self.y * scalar)
    def __repr__(self):
        return f"Vector({self.x}, {self.y})"
    def __abs__(self):
        return (self.x**2 + self.y**2)**0.5
    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

v1 = Vector(1, 2)
v2 = Vector(3, 4)
print(v1 + v2)     # Vector(4, 6) — __add__
print(v1 * 3)      # Vector(3, 6) — __mul__
print(abs(v1))      # 2.236 — __abs__
```

## Q39: What is Python's `abc` module and when to use abstract base classes?
ABCs define interfaces that subclasses must implement. Use `abc.ABC` as base and `@abc.abstractmethod` to mark required methods. ABCs enforce contracts at instantiation time (not at import time). They are useful for: plugin systems, strategy patterns, and ensuring interface compliance across a codebase.

```python
from abc import ABC, abstractmethod

class StorageBackend(ABC):
    @abstractmethod
    def get(self, key: str) -> bytes: ...
    @abstractmethod
    def put(self, key: str, value: bytes) -> None: ...
    @abstractmethod
    def delete(self, key: str) -> None: ...

class S3Storage(StorageBackend):
    def get(self, key: str) -> bytes:
        return s3_client.get_object(Bucket=bucket, Key=key)["Body"].read()
    def put(self, key: str, value: bytes) -> None:
        s3_client.put_object(Bucket=bucket, Key=key, Body=value)
    def delete(self, key: str) -> None:
        s3_client.delete_object(Bucket=bucket, Key=key)

# Instantiating StorageBackend() raises TypeError
# Subclass must implement ALL abstract methods
```

## Q40: What is the Python import system — modules, packages, and circular imports?
Python imports are executed as code: the module body runs top-to-bottom on first import. `import X` gives you `X` as a namespace. `from X import Y` puts `Y` in the current namespace. Circular imports happen when A imports B and B imports A — Python handles this partially (the partially initialized module is used), but it causes `ImportError`. Fixes: move shared code to a third module, use lazy imports inside functions, or restructure to break the cycle.

```python
# Circular import problem
# a.py imports b.py, b.py imports a.py

# Fix: lazy import inside function
def need_b():
    from b import something   # import at call time, not module load
    return something
```

`__init__.py` makes a directory a package (Python 3.3+ implicit namespace packages don't require it). `__all__` controls what `from package import *` exports.

---

## Summary

Python interview questions cluster around four themes: the GIL and concurrency models (threads, multiprocessing, asyncio), memory management (reference counting, GC, shallow vs deep copy), data model mechanics (duck typing, MRO, decorators, context managers), and performance optimization (vectorization, `__slots__`, generators). The deeper questions — descriptors, string interning, `__new__` vs `__init__`, type guard protocols, and the data model — test whether you understand *why* CPython behaves a certain way, not just *what* it does. This is what separates strong candidates from the rest.

## Key Takeaways

- The GIL limits CPU-bound threading but not I/O-bound concurrency; C extensions (NumPy) release the GIL.
- Use `==` for value comparison, `is` only for `None` and singletons.
- Generators are lazy and memory-efficient; list comprehensions are eager and indexable.
- Decorators require `functools.wraps` to preserve metadata; decorators with arguments need three nesting levels.
- Mutable default arguments are the most common Python bug — always use `None` + fresh object.
- `__slots__` saves memory per instance by eliminating `__dict__`; only worth it for millions of instances.
- `deepcopy` is expensive; use shallow copy when nested objects are shared intentionally.

---

## Next
Pair this with the deep build-out in `01-python/interview/concurrency-qa.md` (24 Q&As, semaphores, pools, rate-limiters) for the full Python placement package.
