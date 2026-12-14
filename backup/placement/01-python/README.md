# 01 — Python for AI (full book + OOPs book + runnable practice)

Python is the first technical filter at every company, and OOP is the #1 conceptual topic at service companies.

## What's Here

| Resource | Path | What it gives you |
|---|---|---|
| **Python book (53 Q&A)** | `books/python-interview-book.md` | Data types & mutability, comprehensions, functions/closures, generators, decorators, context managers, OOP essentials, memory & GIL, concurrency (threads/processes/asyncio), errors, files/modules, advanced (lru_cache, typing, walrus, match) |
| **OOPs & Design Patterns book (35 topics)** | `books/oops-design-patterns-book.md` | 4 pillars, MRO & super(), dunders, SOLID with code, Creational (Singleton/Factory/Builder), Structural (Adapter/Decorator/Facade/Proxy/Composite), Behavioral (Observer/Strategy/Command/State), smells & refactoring |
| **Advanced practice (runnable)** | `practice/python-advanced.py` | Stateful decorators, retry, generators & yield from, context managers, asyncio.gather, copy semantics, lru_cache, dataclass, __slots__, property validation, MRO |
| **OOP patterns practice (runnable)** | `practice/oops-patterns.py` | Encapsulation, ABC, inheritance, duck typing, MRO, mixins, Singleton, Factory, Observer, Strategy, Adapter, structural Decorator, Dependency Injection |
| Basics practice | `practice/basics.py` | Variables, loops, functions, classes |
| ML from scratch | `practice/ml-from-scratch.py` | Zero-dependency ML implementations |
| Interview Q&A | `interview/qa.md` | 10 core questions |

## Run

```powershell
cd placement/01-python/practice
python basics.py
python python-advanced.py
python oops-patterns.py
python ml-from-scratch.py
```

## Python Cheat Sheet

| Concept | One-liner |
|---|---|
| Mutable | list, dict, set — changed in place |
| Immutable | int, str, tuple, frozenset |
| `is` vs `==` | identity vs value |
| Generator | `yield` = lazy one-pass sequence |
| Decorator | wrapper function + `functools.wraps` |
| GIL | 1 thread runs bytecode → I/O threads OK, CPU → multiprocessing |
| Memory | refcount + generational GC (circular refs) |
| asyncio | single-thread event loop, `await` suspends |
| Context manager | `__enter__`/`__exit__` or `@contextmanager` |
| MRO | C3 linearization; `super()` = next in chain |
| `__eq__` | always pair with `__hash__` |

## OOP Memory Anchor

```
4 pillars: Encapsulation, Abstraction, Inheritance, Polymorphism (duck typing)
SOLID: Single, Open/Closed, Liskov, Interface Segregation, Dependency Inversion
Creational: Singleton, Factory, Abstract Factory, Builder
Structural: Adapter, Decorator, Facade, Proxy, Composite
Behavioral: Observer, Strategy, Command, Template, State, Chain of Responsibility
```
