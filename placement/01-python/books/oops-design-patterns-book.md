# OOPs & Design Patterns — Complete Interview Book

OOP is THE most asked subject at service companies (TCS/Infosys/Wipro/Accenture always ask "four pillars + one design pattern example"), and product companies ask SOLID + pattern scenarios. Everything below is Python.

---

## Chapter 1 — The Four Pillars

### 1. Encapsulation
Bundle data + methods; hide internal state behind a controlled interface.

```python
class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = balance        # name-mangled -> _BankAccount__balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("amount must be positive")
        self.__balance += amount

    @property
    def balance(self):                  # read-only access
        return self.__balance
```

- `_x` = private by CONVENTION; `__x` = name-mangled (still accessible via `_Class__x`, Python trusts you).
- `@property` = getter; `@x.setter` = controlled write. Use when getting/setting needs validation, caching, or lazy computation.

**Why:** prevents invalid state (negative balance), decouples interface from implementation — you can change internals without breaking callers.

### 2. Abstraction
Expose WHAT, hide HOW — contract without implementation.

```python
from abc import ABC, abstractmethod

class PaymentGateway(ABC):
    @abstractmethod
    def charge(self, amount: float) -> str: ...

class Razorpay(PaymentGateway):
    def charge(self, amount): return f"charged {amount} via razorpay"

class Stripe(PaymentGateway):
    def charge(self, amount): return f"charged {amount} via stripe"
```
`ABC` + `@abstractmethod` = cannot instantiate `PaymentGateway` — forces subclasses to implement.

**Abstraction vs Encapsulation (must nail this):** abstraction hides *implementation details* (what it does); encapsulation hides *data and state* (how it's protected). Abstract class = interface contract; encapsulation = protected data.

### 3. Inheritance
Code reuse via IS-A relationship. Single inheritance in Python (multiple via mixins).

```python
class Vehicle:
    def __init__(self, brand): self.brand = brand
    def start(self): return f"{self.brand} started"

class Car(Vehicle):
    def __init__(self, brand, doors):
        super().__init__(brand)         # NEVER skip super().__init__
        self.doors = doors

class Bike(Vehicle):
    def start(self): return "kick-started"   # override
```

**Composition over inheritance:** `class Engine: ...` then `class Car: self.engine = Engine()` — a car HAS an engine, not IS one. Prefer composition for flexibility; inheritance for true IS-A + code reuse.

### 4. Polymorphism
Same interface, different behavior — works without knowing the concrete type.

```python
def drive(v: Vehicle):
    print(v.start())

drive(Car("Toyota", 4))    # "Toyota started"
drive(Bike("Hero"))        # "kick-started"
```
**Duck typing:** "if it walks like a duck and quacks like a duck, it's a duck" — `drive()` accepts ANY object with `.start()`. Dynamic dispatch at runtime = runtime polymorphism; method overloading doesn't exist in Python (last definition wins) — use default args or `*args` instead.

---

## Chapter 2 — Method Resolution Order & super()

### 5. MRO (C3 Linearization)
Python resolves `obj.method()` by linearizing the class hierarchy. Check: `print(Class.mro())`.

```python
class A: ...
class B(A): ...
class C(A): ...
class D(B, C): ...
# D.mro() == [D, B, C, A, object]
```
Diamond problem (`D` inherits from `B` and `C`, both from `A`): A's method runs ONCE, not twice — that's the whole point of C3.

### 6. super() = next in MRO
With multiple inheritance `super()` does NOT mean "parent" — it means "next class in MRO". This makes cooperative multiple inheritance work:

```python
class LoggingMixin:
    def log(self): return f"[logged from {self.__class__.__name__}]"
```

### 7. Mixins
Small reusable classes providing behavior, combined by multiple inheritance: `class LoggedService(Service, LoggingMixin)`. No `__init__` of their own, name ending in Mixin.

---

## Chapter 3 — Special Methods & Protocols

### 8. The complete dunder cheat table

| Dunder | Purpose | Example |
|---|---|---|
| `__init__` | constructor | `Point(1, 2)` |
| `__repr__` | dev-friendly, unambiguous, ideally `eval`-able | logs, debugging |
| `__str__` | user-friendly print | `print(obj)` |
| `__eq__` + `__hash__` | equality + dict/set membership | MUST pair them |
| `__lt__` | sorting | `sorted(objects)` |
| `__len__` | `len(x)` | `__bool__` fallback |
| `__getitem__` / `__setitem__` | `x[i]` | custom containers |
| `__iter__` / `__next__` | iteration | custom iterators |
| `__call__` | call instance as function | callable classes, decorators |
| `__enter__` / `__exit__` | `with` statement | resources |
| `__getattr__` | attribute NOT found | lazy attrs, proxies |
| `__getattribute__` | ALL attribute access | careful, easy infinite recursion |
| `__slots__` | fixed attributes, less memory | mass objects |
| `__add__`, `__mul__` | operator overloading | vector math |

### 9. `__eq__`/`__hash__` golden rules
- `__hash__ = None` if you define `__eq__` on a mutable class — or it silently stops being hashable.
- Hash must never change after insertion into dict/set.
- `frozen=True` dataclass → both generated for you.

### 10. Protocol vs ABC
`typing.Protocol` = structural typing (duck typing, static-checked): "any class with `.area()` is a Shape". ABC = nominal inheritance contract. Protocol when you want flexibility, ABC when you control the hierarchy.

---

## Chapter 4 — SOLID (the interview favorite)

### S — Single Responsibility
A class has ONE reason to change. Split "User" into `User` (data), `UserRepository` (DB), `UserNotifier` (email), `UserSerializer` (JSON). **Smell:** class with >10 methods or methods touching different concerns.

### O — Open/Closed
Open for extension, CLOSED for modification — add behavior without editing existing classes.

```python
class DiscountStrategy:
    def apply(self, price): return price

class FestiveDiscount(DiscountStrategy):
    def apply(self, price): return price * 0.8

class VIPDiscount(DiscountStrategy):
    def apply(self, price): return price * 0.6

def checkout(price, strategy: DiscountStrategy):
    return strategy.apply(price)      # new strategy = new class, no edits
```
**Bad:** `if user.is_vip: price *= 0.6 elif is_festive: ...` — every new case edits the function.

### L — Liskov Substitution
A subclass must be usable ANYWHERE its parent is. Violations: overriding methods that raise instead of returning, weakening preconditions, returning `None` where parent returns a value.

```python
# VIOLATION: Square inherits Rectangle, set_width breaks it
class Rectangle:
    def __init__(self, w, h): self.w, self.h = w, h
    def area(self): return self.w * self.h

# Square.set_width(h) must ALSO change w — violates parent contract.
# FIX: no Square subclass; Square IS NOT a Rectangle substitute.
```

### I — Interface Segregation
Don't force clients to depend on methods they don't use. Fat interfaces → split.

```python
class Machine(ABC):
    @abstractmethod
    def print(self): ...
    @abstractmethod
    def scan(self): ...      # a simple Printer is now forced to implement scan

class Printer(Machine):
    def print(self): ...
    def scan(self): raise NotImplementedError   # SMELL!
```
**Fix:** `Printer` interface, `Scanner` interface, `MultiFunctionPrinter(Printer, Scanner)`.

### D — Dependency Inversion
Depend on abstractions, not concretions. High-level policy shouldn't import low-level details.

```python
class EmailSender(ABC):
    @abstractmethod
    def send(self, msg): ...

class SmtpSender(EmailSender):
    def send(self, msg): ...

class NotificationService:
    def __init__(self, sender: EmailSender):   # injected, not constructed
        self.sender = sender                    # swap Smtp -> SQS without editing this
```
**Dependency Injection** = wiring it from outside (`NotificationService(SmtpSender())`), enabling easy tests with a fake sender.

---

## Chapter 5 — Creational Design Patterns

### 11. Singleton
One instance globally (DB connection, config, logger).

```python
class Config:
    _instance = None
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
```
**Python-idiomatic:** a module-level object IS a singleton; `functools.lru_cache` covers "memoized single value". Interview answer: mention problems (global state, hidden dependencies, hard testing) — modern consensus prefers DI over Singleton.

### 12. Factory Method
Create objects without specifying concrete class — choose by a key.

```python
class NotificationFactory:
    @staticmethod
    def create(kind: str):
        if kind == "email": return EmailSender()
        if kind == "sms": return SmsSender()
        raise ValueError(f"unknown {kind}")
```
**Used when:** creation logic is complex, or the caller shouldn't know concrete classes.

### 13. Abstract Factory
Family of related objects — UI themes: `DarkThemeFactory` yields `DarkButton`, `DarkPanel`.

### 14. Builder
Step-by-step construction of complex objects, fluent interface:

```python
OrderBuilder().with_items(items).with_discount(coupon).with_address(addr).build()
```

### 15. Prototype
Clone existing objects (deepcopy) instead of re-building.

---

## Chapter 6 — Structural Patterns

### 16. Adapter
Make incompatible interfaces talk — like a travel plug adapter.

```python
class LegacyPayment:
    def pay_inr(self, amt): ...

class PaymentAdapter:                     # adapts legacy to modern interface
    def __init__(self, legacy): self.legacy = legacy
    def charge(self, amount): return self.legacy.pay_inr(amount)
```

### 17. Decorator (structural)
Wrap objects to add behavior dynamically (NOT the Python function decorator — same idea, objects).

```python
class Coffee: 
    def cost(self): return 5

class MilkDecorator:
    def __init__(self, coffee): self.coffee = coffee
    def cost(self): return self.coffee.cost() + 1.5
```

### 18. Facade
One simplified interface over a complex subsystem — `OrderService` hiding `Inventory`, `Payments`, `Shipping`, `Notifications`.

### 19. Proxy
Stand-in controlling access to the real object — lazy init, caching, auth, logging.

### 20. Composite
Tree structures where leaves and branches share an interface (file system, DOM).

### 21. Bridge / Flyweight
Bridge = separate abstraction from implementation. Flyweight = share immutable state across many objects (memory optimization).

---

## Chapter 7 — Behavioral Patterns

### 22. Observer
Subject notifies subscribers on state change (event systems, pub/sub).

```python
class NewsAgency:
    def __init__(self): self.subscribers = []
    def subscribe(self, fn): self.subscribers.append(fn)
    def publish(self, news):
        for fn in self.subscribers: fn(news)
```

### 23. Strategy
Swap algorithms at runtime — the O of SOLID (see checkout example).

### 24. Command
Encapsulate a request as an object — undo/redo, queues, task scheduling.

### 25. Template Method
Skeleton in base class, steps overridden in subclasses — like `DataProcessor` with abstract `parse()` / `transform()` hooks.

### 26. Iterator
Sequential access without exposing internals — Python's `__iter__`/`__next__` IS this pattern.

### 27. State
Object changes behavior when its internal state changes — TCP connection, order status machine.

### 28. Chain of Responsibility
Pass request along a chain until someone handles it (middleware pipeline — exactly how FastAPI/Express middleware works).

### 29. Memento / Mediator / Visitor
Memento = snapshot for undo. Mediator = central hub decoupling components (chat room). Visitor = add operations to object structures without modifying them.

---

## Chapter 8 — Design & Code Smell Questions

### 30. What makes a class "well-designed"?
Single responsibility, few collaborators, stable dependencies (depends on abstractions), small interface, testable via injection.

### 31. Top code smells to name in interviews
God class, long method, feature envy, shotgun surgery, duplicated code, primitive obsession, lazy class, message chains.

### 32. Refactoring moves to mention
Extract method, extract class, replace conditionals with polymorphism (Strategy), introduce parameter object, replace constructor with factory.

### 33. OOP vs Functional (hot topic)
| | OOP | Functional |
|---|---|---|
| State | encapsulated, mutable | immutable, pure functions |
| Code reuse | inheritance, composition | higher-order functions |
| Testing | mock objects | pure functions, no mocks |
| Concurrency | shared state + locks | immutable data, no races |
| Best for | domain modeling, UIs | data pipelines, transforms |

Python supports both — pick per problem; your data/ML pipelines are naturally functional; business domains are naturally OOP.

### 34. Abstract class vs Interface
Python has no `interface` keyword — `ABC` with only abstract methods ≈ interface; ABC with concrete methods = abstract class. Name both in your answer.

### 35. Overloading vs Overriding
- **Overriding:** child redefines parent's method — Python does this.
- **Overloading:** same name, different signatures — Python does NOT (use default args).

---

## Final Recap (memory anchor)

```
4 pillars: Encapsulation, Abstraction, Inheritance, Polymorphism
SOLID: Single, Open/Closed, Liskov, Interface Segregation, Dependency Inversion
Creational: Singleton, Factory, Abstract Factory, Builder, Prototype
Structural: Adapter, Decorator, Facade, Proxy, Composite, Bridge, Flyweight
Behavioral: Observer, Strategy, Command, Template, State, Iterator, Chain, Mediator, Memento
Python quirks: __eq__ needs __hash__, super() = MRO next, no overloading, duck typing
```
