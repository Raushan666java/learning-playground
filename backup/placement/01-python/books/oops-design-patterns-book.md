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
- `frozen=True` dataclass -> both generated for you.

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
Don't force clients to depend on methods they don't use. Fat interfaces -> split.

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
Step-by-step construction of complex objects, fluent interface.

```python
class QueryBuilder:
    def __init__(self):
        self._table = None
        self._conditions = []
        self._order_by = None
        self._limit = None

    def table(self, name):
        self._table = name
        return self

    def where(self, condition):
        self._conditions.append(condition)
        return self

    def order_by(self, column, desc=False):
        self._order_by = f"{column} {'DESC' if desc else 'ASC'}"
        return self

    def limit(self, n):
        self._limit = n
        return self

    def build(self):
        if not self._table:
            raise ValueError("table is required")
        sql = f"SELECT * FROM {self._table}"
        if self._conditions:
            sql += " WHERE " + " AND ".join(self._conditions)
        if self._order_by:
            sql += f" ORDER BY {self._order_by}"
        if self._limit:
            sql += f" LIMIT {self._limit}"
        return sql

# Usage
query = (QueryBuilder()
         .table("employees")
         .where("salary > 50000")
         .where("department = 'engineering'")
         .order_by("salary", desc=True)
         .limit(10)
         .build())
print(query)
```

**Real-world:** Django QuerySet, SQLAlchemy query builder, Java Lombok @Builder. Separates construction from representation; same building process creates different products.

### 15. Prototype
Clone existing objects (deepcopy) instead of re-building.

```python
import copy

class PrototypeRegistry:
    def __init__(self):
        self._prototypes = {}

    def register(self, key, obj):
        self._prototypes[key] = obj

    def clone(self, key):
        return copy.deepcopy(self._prototypes[key])

registry = PrototypeRegistry()
prototype = {"type": "report", "format": "pdf", "headers": []}
registry.register("pdf_report", prototype)
new_report = registry.clone("pdf_report")
new_report["headers"] = ["Date", "Amount"]
```

**When to mention:** expensive object creation (DB connections, complex configs), when you want to avoid subclass proliferation.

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

**Real-world:** wrapping a third-party SDK behind your own interface so you can swap it later; converting XML API responses to JSON for your app.

### 17. Decorator (structural)
Wrap objects to add behavior dynamically (NOT the Python function decorator — same idea, objects).

```python
class Coffee: 
    def cost(self): return 5

class MilkDecorator:
    def __init__(self, coffee): self.coffee = coffee
    def cost(self): return self.coffee.cost() + 1.5
```

**Real-world:** Python `logging.StreamHandler` wrappers, `functools.wraps` pattern, HTTP middleware.

### 18. Facade
One simplified interface over a complex subsystem — `OrderService` hiding `Inventory`, `Payments`, `Shipping`, `Notifications`.

```python
class OrderFacade:
    def __init__(self, inventory, payment, shipping, notifier):
        self.inventory = inventory
        self.payment = payment
        self.shipping = shipping
        self.notifier = notifier

    def place_order(self, user, item, address):
        if not self.inventory.reserve(item):
            raise ValueError("out of stock")
        self.payment.charge(user, item.price)
        tracking = self.shipping.schedule(item, address)
        self.notifier.send(user, f"Order placed! Tracking: {tracking}")
        return tracking
```

**Interview angle:** Facade simplifies client code but doesn't add new functionality; Adapter changes the interface; Decorator adds behavior.

### 19. Proxy
Stand-in controlling access to the real object — lazy init, caching, auth, logging.

```python
class ImageProxy:
    def __init__(self, filename):
        self.filename = filename
        self._real = None

    def display(self):
        if self._real is None:
            self._real = RealImage(self.filename)   # lazy load
        self._real.display()
```

**Types:** virtual proxy (lazy init), protection proxy (access control), caching proxy (cache results), logging proxy (audit calls).

### 20. Composite
Tree structures where leaves and branches share an interface (file system, DOM).

```python
class Component(ABC):
    @abstractmethod
    def size(self) -> int: ...

class File(Component):
    def __init__(self, name, size): self.name = name; self._size = size
    def size(self): return self._size

class Folder(Component):
    def __init__(self, name): self.name = name; self.children = []
    def add(self, component): self.children.append(component)
    def size(self): return sum(c.size() for c in self.children)

root = Folder("root")
root.add(File("readme.md", 500))
src = Folder("src")
src.add(File("main.py", 2000))
src.add(File("utils.py", 800))
root.add(src)
print(root.size())  # 3300
```

**Real-world:** file systems, GUI widget trees, org charts, menu systems.

### 21. Bridge / Flyweight
Bridge = separate abstraction from implementation. Flyweight = share immutable state across many objects (memory optimization).

```python
# Bridge: Shape abstraction + Color implementation
class Color(ABC):
    @abstractmethod
    def fill(self): ...

class Red(Color):
    def fill(self): return "red"

class Shape(ABC):
    def __init__(self, color: Color): self.color = color
    @abstractmethod
    def draw(self): ...

class Circle(Shape):
    def draw(self): return f"drawing circle in {self.color.fill()}"

# Flyweight: shared character glyph data
class GlyphFactory:
    _cache = {}
    @classmethod
    def get_glyph(cls, char):
        if char not in cls._cache:
            cls._cache[char] = {"char": char, "width": 10, "font": "arial"}
        return cls._cache[char]
```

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

**Real-world:** Django signals, Redis pub/sub, React state management, event emitters.

### 23. Strategy
Swap algorithms at runtime — the O of SOLID (see checkout example).

### 24. Command
Encapsulate a request as an object — undo/redo, queues, task scheduling.

```python
class Command(ABC):
    @abstractmethod
    def execute(self): ...
    @abstractmethod
    def undo(self): ...

class TextEditor:
    def __init__(self): self.content = ""

class InsertCommand(Command):
    def __init__(self, editor, text):
        self.editor = editor
        self.text = text
        self.position = len(editor.content)
    def execute(self):
        self.editor.content += self.text
    def undo(self):
        self.editor.content = self.editor.content[:self.position]

class History:
    def __init__(self): self.stack = []
    def push(self, cmd): self.stack.append(cmd); cmd.execute()
    def pop(self):
        if self.stack:
            cmd = self.stack.pop()
            cmd.undo()
```

**Real-world:** text editor undo/redo, transaction systems, macro recording.

### 25. Template Method
Skeleton in base class, steps overridden in subclasses — like `DataProcessor` with abstract `parse()` / `transform()` hooks.

```python
class DataProcessor(ABC):
    def process(self, raw):
        data = self.parse(raw)
        cleaned = self.transform(data)
        self.save(cleaned)

    @abstractmethod
    def parse(self, raw): ...

    @abstractmethod
    def transform(self, data): ...

    def save(self, data): print(f"saving {len(data)} records")

class CSVProcessor(DataProcessor):
    def parse(self, raw): return [line.split(",") for line in raw.strip().split("\n")]
    def transform(self, data): return [{"name": r[0], "age": int(r[1])} for r in data]

class JSONProcessor(DataProcessor):
    def parse(self, raw): import json; return json.loads(raw)
    def transform(self, data): return [{"name": r["name"], "age": int(r["age"])} for r in data]
```

**Real-world:** Django class-based views (`get()`, `post()` hooks), unittest `setUp`/`tearDown`, HTTP middleware pipelines.

### 26. Iterator
Sequential access without exposing internals — Python's `__iter__`/`__next__` IS this pattern.

```python
class Countdown:
    def __init__(self, start): self.start = start
    def __iter__(self): return self
    def __next__(self):
        if self.start <= 0:
            raise StopIteration
        self.start -= 1
        return self.start + 1

for n in Countdown(5):
    print(n, end=" ")  # 5 4 3 2 1
```

**Real-world:** database cursors, file line readers, tree traversals, lazy generators.

### 27. State
Object changes behavior when its internal state changes — TCP connection, order status machine.

```python
class OrderState(ABC):
    @abstractmethod
    def next(self, order): ...
    @abstractmethod
    def status(self) -> str: ...

class PendingState(OrderState):
    def next(self, order):
        order.state = ShippedState()
    def status(self): return "pending"

class ShippedState(OrderState):
    def next(self, order):
        order.state = DeliveredState()
    def status(self): return "shipped"

class DeliveredState(OrderState):
    def next(self, order):
        raise RuntimeError("already delivered")
    def status(self): return "delivered"

class Order:
    def __init__(self): self.state = PendingState()
    def advance(self): self.state.next(self)
    def status(self): return self.state.status()
```

### 28. Chain of Responsibility
Pass request along a chain until someone handles it (middleware pipeline — exactly how FastAPI/Express middleware works).

```python
class Handler(ABC):
    def __init__(self): self._next = None
    def set_next(self, handler): self._next = handler; return handler
    def handle(self, request):
        if self._next:
            return self._next.handle(request)
        return None

class AuthHandler(Handler):
    def handle(self, request):
        if not request.get("token"):
            return "auth failed"
        return super().handle(request)

class RateLimitHandler(Handler):
    def handle(self, request):
        # check rate limit
        return super().handle(request)
```

### 29. Mediator / Memento / Visitor

**Mediator** — central hub decoupling components (chat room).

```python
class ChatRoom:
    def __init__(self): self.users = {}
    def register(self, user): self.users[user.name] = user
    def send(self, message, sender, to=None):
        if to:
            to.receive(message, sender)
        else:
            for name, user in self.users.items():
                if user != sender:
                    user.receive(message, sender)

class ChatUser:
    def __init__(self, name, room): self.name = name; self.room = room; room.register(self)
    def send(self, msg, to=None): self.room.send(msg, self, to)
    def receive(self, msg, sender): print(f"{self.name} got from {sender.name}: {msg}")
```

**Memento** — snapshot for undo.

```python
class Editor:
    def __init__(self): self._text = ""
    def type(self, words): self._text += words
    def save(self): return Memento(self._text)
    def restore(self, memento): self._text = memento.text

class Memento:
    def __init__(self, text): self._text = text
    @property
    def text(self): return self._text

class Caretaker:
    def __init__(self, editor): self.editor = editor; self._history = []
    def save(self): self._history.append(self.editor.save())
    def undo(self):
        if self._history:
            self.editor.restore(self._history.pop())
```

**Visitor** — add operations to object structures without modifying them.

```python
class Element(ABC):
    @abstractmethod
    def accept(self, visitor): ...

class Paragraph(Element):
    def accept(self, visitor): return visitor.visit_paragraph(self)

class Image(Element):
    def accept(self, visitor): return visitor.visit_image(self)

class HTMLVisitor:
    def visit_paragraph(self, p): return "<p>paragraph content</p>"
    def visit_image(self, i): return "<img src='image.png'/>"
```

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
Python has no `interface` keyword — `ABC` with only abstract methods = interface; ABC with concrete methods = abstract class. Name both in your answer.

### 35. Overloading vs Overriding
- **Overriding:** child redefines parent's method — Python does this.
- **Overloading:** same name, different signatures — Python does NOT (use default args).

---

## Chapter 9 — Pattern-Selection Decision Table

Use this table to decide which pattern to apply in an interview scenario.

| Scenario | Pattern | Why |
|---|---|---|
| Need exactly one instance globally | Singleton | Global config, DB connection pool |
| Object creation is complex/varying | Factory Method | Caller picks type by key, hides construction |
| Family of related objects (themes, platforms) | Abstract Factory | Ensures consistency across a product family |
| Building complex objects step by step | Builder | Fluent API, partial construction, validation at build time |
| Copying/cloning existing expensive objects | Prototype | Avoid re-creation cost |
| Two incompatible interfaces need to work together | Adapter | Translate interface A to interface B |
| Add behavior without modifying the original class | Decorator (structural) | Stackable, runtime composition |
| Simplify access to a complex subsystem | Facade | One clean API over many components |
| Control access to an object (lazy, cache, auth) | Proxy | Virtual, protection, caching, logging proxy |
| Tree of uniform components (files, menus) | Composite | Treat leaves and composites identically |
| Separate abstraction from implementation axis | Bridge | Two independent hierarchies |
| Share common state across many tiny objects | Flyweight | Memory optimization for mass objects |
| Object behavior changes with internal state | State | Eliminate large switch/if-else on state |
| Pass request through a chain of handlers | Chain of Responsibility | Middleware, validation pipelines |
| One-to-many notification on state change | Observer | Pub/sub, event systems, React-like reactivity |
| Swap algorithms at runtime | Strategy | Sort strategies, payment methods, pricing |
| Encapsulate requests as objects (undo/redo) | Command | Reversible operations, task queues, macros |
| Define skeleton, let subclasses fill steps | Template Method | Framework hooks (Django views, unittest) |
| Sequential access without exposing internals | Iterator | Custom traversal, lazy generators |
| Decouple many components via central hub | Mediator | Chat rooms, flight control, form validation |
| Snapshot object state for undo | Memento | Editor undo, transaction rollback |
| Add operations without modifying element classes | Visitor | Compiler AST traversals, document export |

---

## Chapter 10 — Common Mistakes in OOP Interviews

```python
# Forgetting super().__init__() in child class
# Child never initializes parent state -> AttributeError later

# Using inheritance when composition is better
# "Car is-a Engine" is wrong; "Car has-an Engine" is right.
# IS-A vs HAS-A: only inherit for genuine type hierarchies (Animal -> Dog)

# Defining __eq__ without __hash__
# Object becomes unhashable (can't use in sets/dicts) unless you set __hash__ = None explicitly

# Confusing Singleton with module-level object
# In Python, a module IS a singleton. Only use class Singleton for interview discussion.

# Not calling super().method() in MRO chains
# Breaks cooperative multiple inheritance; always call super() when using mixins.

# Overriding __getattribute__ and causing infinite recursion
# Every attribute access triggers __getattribute__. If you call self.x inside it, recursion.

# Using mutable default arguments
# def f(x=[]): x.append(1)  # shared across ALL calls!
# Fix: def f(x=None): x = x or []

# Confusing "abstract class" with "interface" in Python
# Both are ABCs. An interface has ONLY abstract methods; an abstract class can have concrete ones too.

# Confusing Adapter vs Decorator
# Adapter changes interface; Decorator adds behavior to the SAME interface.

# Not using dataclasses for simple data containers
# @dataclass(auto_init=True, frozen=True) saves boilerplate for DTOs/value objects.
```

---

## Chapter 11 — 5-MCQ Quiz

1. Which SOLID principle states that a class should have only one reason to change?
   a) Open/Closed  b) Single Responsibility  c) Liskov Substitution  d) Interface Segregation
   **Answer: b**

2. In the Builder pattern, the `build()` method is typically called:
   a) In `__init__`  b) After all setters are chained  c) Automatically  d) Before any setter
   **Answer: b**

3. Which pattern is best for undo/redo functionality?
   a) Observer  b) Strategy  c) Command  d) Memento
   **Answer: c** (Command executes actions; Memento stores state snapshots. Both are used together.)

4. The Composite pattern is most useful when:
   a) You need to swap algorithms  b) You have a tree of objects that share a common interface  c) You want lazy initialization  d) You need pub/sub
   **Answer: b**

5. Which pattern decouples components by routing all communication through a central hub?
   a) Observer  b) Strategy  c) Mediator  d) Facade
   **Answer: c**

---

## Chapter 12 — Exercises

1. **Builder Exercise:** Implement a `QueryBuilder` that supports `table()`, `where()`, `order_by()`, `limit()`, and `build()` returning a SQL string. Chain all methods. Handle the case where no table is set.

2. **Observer Exercise:** Build a `StockMarket` subject and `MobileApp`/`WebApp` observers. When stock price changes, all observers are notified with the new price.

3. **State Exercise:** Implement a `TrafficLight` with states `RedState`, `GreenState`, `YellowState`. Each state defines how long it lasts and what the next state is.

4. **Composite Exercise:** Model a company org chart with `Employee` (leaf, has salary) and `Department` (composite, salary = sum of children). Compute total payroll.

5. **Mediator Exercise:** Build an `AirTrafficControl` mediator with `Flight` objects. Flights register, request takeoff/landing, and the mediator coordinates (no two flights on the same runway).

6. **Template Method Exercise:** Create a `DataPipeline` base class with `extract()`, `transform()`, `load()` methods. `extract()` and `load()` are abstract. `transform()` is concrete (cleans nulls). Build `CSVToDatabasePipeline` and `APIToFilePipeline`.

7. **Flyweight Exercise:** Implement a `CharacterFactory` that shares `Glyph` objects for each unique character. Process a 1000-character document and print how many `Glyph` objects were actually created (should be <= 26 for lowercase English).

---

## Final Recap (memory anchor)

```
4 pillars: Encapsulation, Abstraction, Inheritance, Polymorphism
SOLID: Single, Open/Closed, Liskov, Interface Segregation, Dependency Inversion
Creational: Singleton, Factory, Abstract Factory, Builder, Prototype
Structural: Adapter, Decorator, Facade, Proxy, Composite, Bridge, Flyweight
Behavioral: Observer, Strategy, Command, Template, State, Iterator, Chain, Mediator, Memento, Visitor
Python quirks: __eq__ needs __hash__, super() = MRO next, no overloading, duck typing
Decision rule: IS-A = inheritance, HAS-A = composition, can swap = strategy, undo = command+memento
```
