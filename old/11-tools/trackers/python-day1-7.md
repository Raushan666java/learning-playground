# Python Interview Cheat Sheet — Days 1–7

One page per topic. The 5 formulas + the 3 most-asked questions.
Read aloud weekly. Interview = recall under pressure; this is your weapon.

---

## Day 1: Variables & Data Types

**Formulas**
```python
# Mutable vs Immutable (asked constantly)
immutable: int, float, str, tuple, frozenset   # can't change in place
mutable:   list, dict, set                     # can change in place

# Type checking
type(x)            # <class 'int'>
isinstance(x, int) # usually preferred (handles inheritance)

# f-strings
f"{name} earns {salary:,.2f} AED"
```

**Top 3 Questions**
1. What is the difference between mutable and immutable types? → String is immutable; `s += "x"` creates a NEW string.
2. `==` vs `is`? → `==` compares VALUE, `is` compares IDENTITY (same object in memory).
3. What is the difference between a list and a tuple? → List mutable, tuple immutable (tuple = faster, usable as dict key).

---

## Day 2: Control Flow

**Formulas**
```python
# Truthy/falsy (Python gotcha)
falsy: 0, "", [], {}, (), None, False
if not items:  # idiom for "empty collection"

# Loop patterns
for i, val in enumerate(items):     # need index AND value
for k, v in my_dict.items():        # iterate dict pairs
[expr for item in items if cond]    # list comprehension

# while with break/continue
```

**Top 3 Questions**
1. What are the 5 falsy values? → 0, "", [], {}, None (and False explicitly).
2. `range()` — `range(5)`, `range(2, 8)`, `range(0, 10, 2)` → start, stop (exclusive), step. Note: STOP is EXCLUSIVE.
3. List comprehension pattern? → `[expr for item in iterable if condition]`.

---

## Day 3: Strings & Collections

**Formulas**
```python
s.lower() / s.upper() / s.strip() / s.split() / s.startswith("x")
s[::-1]                 # reverse string (slicing: [start:stop:step])
d.get("key", default)   # safe dict access
set(a) & set(b)         # intersection
```

**Top 3 Questions**
1. What does `s[::-1]` do and why? → Reverses: slice step -1 walks backwards.
2. What is the difference between `list.append` and `list.extend`? → append adds ONE item, extend merges another iterable.
3. How do you remove duplicates from a list? → `list(set(items))` — but careful: loses order; use dict.fromkeys to keep order.

---

## Day 4: Functions

**Formulas**
```python
def f(a, b, *args, **kwargs): ...
# *args  = extra positional -> tuple
# **kwargs = extra keyword  -> dict
lambda x: x * 2   # tiny anonymous function

# Default args gotcha
def f(items=[]): ...   # NEVER use mutable defaults! Use None
def f(items=None):
    items = items or []
```

**Top 3 Questions**
1. `*args` and `**kwargs`? → catch extra positional args (tuple) and keyword args (dict).
2. What is a lambda and when used? → Anonymous one-line function; common with sorted(key=), map, filter.
3. Why is a mutable default argument dangerous? → The default is created ONCE at def time and shared across calls → surprising state.

---

## Day 5: Modules & Packages

**Formulas**
```python
import math; from math import sqrt as s
from collections import Counter, defaultdict, deque, namedtuple
if __name__ == "__main__":   # runs only when executed directly, NOT when imported

# A package = a folder with __init__.py
```

**Top 3 Questions**
1. What does `if __name__ == "__main__":` do? → Guards code so it only runs when the file is executed directly, not imported.
2. `import X` vs `from X import Y`? → import → `math.sqrt`; from → `sqrt` directly (risk of name clash).
3. Difference between a module and a package? → Module = single .py file; Package = folder with `__init__.py` containing modules.

---

## Day 6: File I/O & Exceptions

**Formulas**
```python
with open(f, "r", encoding="utf-8") as fh:   # r / w / a / r+ / b
for line in fh:                               # memory-safe iteration

try: risky()
except ValueError:
except (TypeError, KeyError) as e:
else:    # only on success
finally: # ALWAYS

json.load / json.dump        # files
json.loads / json.dumps      # strings
```

**Top 3 Questions**
1. Why use `with`? → Context manager auto-closes the file even on exceptions (or you leak file handles).
2. Order of try/except/else/finally? → else runs only if NO exception; finally ALWAYS runs (cleanup).
3. `json.dump` vs `json.dumps`? → dump writes to a FILE, dumps returns a STRING.

---

## Day 7: OOP

**Formulas**
```python
class X(Base):
    def __init__(self, a):
        super().__init__()       # call parent
        self.a = a               # instance attr
    def __str__(self): ...       # user-readable
    def __repr__(self): ...      # dev/debug readable

@property
def balance(self): return self._x

@classmethod   # got cls -> alternative constructors
@staticmethod  # no self/cls -> utilities
@dataclass     # free __init__/__repr__/__eq__
```

**Top 3 Questions**
1. Class attribute vs instance attribute? → class attr shared by ALL instances; instance attr unique per object.
2. What is MRO? → Method Resolution Order: the search path for methods (D → B → C → A → object); Python uses C3 linearization.
3. `__str__` vs `__repr__`? → `__str__` for print/user, `__repr__` for debugging; `print(f"{obj!r}")` calls repr.

---

## THE 30-SECOND SUCCESS PHRASE (for interviews)
"Python data types split into mutable and immutable. I use `with` for files so handles don't leak,
try/except/else/finally for clean error handling, dataclasses to cut boilerplate, and abstract base
classes to define model contracts - the same way sklearn and LangChain structure their APIs."

---

## Day: 1 2 3 4 5 6 7     Next review date: ___ / ___ / ___