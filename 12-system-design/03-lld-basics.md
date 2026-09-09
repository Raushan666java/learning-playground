# Low-Level Design (LLD)

---

## Learning Objectives
- Understand what LLD is and how it differs from HLD
- Apply classes, responsibilities, and SOLID in real designs
- Draw a class diagram using UML notation (text/mermaid)
- Follow a step-by-step noun/verb method to find classes and methods
- Design Parking Lot, Library Management, and Vending Machine systems
- Recognize when to use Strategy, Observer, Factory, Singleton, and State patterns

---

## What is LLD vs HLD?

```
High-Level Design (HLD) = "what the system is made of"
  - Components: load balancers, services, databases, queues, CDNs
  - Data flow between components
  - Scalability, availability, fault tolerance
  - Audience: architects, 10,000-foot view

Low-Level Design (LLD) = "how one component is built"
  - Classes, objects, methods, attributes
  - Relationships between classes (has-a, is-a, uses-a)
  - Data structures and algorithms inside a single service
  - Audience: the engineer who writes the code
```

### How they differ

```
                HLD                          LLD
──────────────────────────────────────────────────────────
Scope          Whole system                 One module/class
Question       "Where is the DB?"           "How does the DB class save?"
Output         Component diagram            Class diagram, methods
Focus          Scalability, latency         SOLID, cohesion, coupling
Tools          Nginx, Redis, Kafka          Design patterns, OOP
Tests          Load tests                   Unit tests
```

In a real interview you might get an HLD round and a separate LLD round. HLD asks "design a newsfeed"; LLD asks "design a Parking Lot class structure". Both matter, but they test opposite skill levels.

---

## Core LLD Toolkit: Classes, Responsibilities, SOLID

An LLD answer is built from well-designed classes. A class bundles __state__ (attributes) and __behavior__ (methods). The key question for every class is: __what is this class responsible for?__

### Responsibility checklist
- One class, one job (Single Responsibility)
- Public interface exposes "what", hides "how" (encapsulation)
- Depend on abstractions, not concretions (Dependency Inversion)
- Open for extension, closed for modification (Open/Closed)

```python
class ParkingSlot:
    def __init__(self, slot_id, slot_type):
        self.slot_id = slot_id
        self.slot_type = slot_type      # "compact", "large", "electric"
        self.vehicle = None             # None means free

    def is_free(self):
        return self.vehicle is None

    def park(self, vehicle):
        if not self.is_free():
            raise ValueError("Slot already occupied")
        self.vehicle = vehicle

    def vacate(self):
        self.vehicle = None
```

Notice: `ParkingSlot` knows nothing about pricing or tickets. That is a separate responsibility living in another class.

---

## Drawing a Class Diagram (UML notation)

A class diagram shows three sections per box: name, attributes, methods. Relationships use arrows with multiplicity.

```
        ┌─────────────────────────────┐
        │         ParkingLot          │   ← class name
        ├─────────────────────────────┤
        │ - total_slots: int          │   ← attributes (-private, +public)
        │ - slots: dict[int, Slot]    │
        ├─────────────────────────────┤
        │ + park(vehicle) : Ticket    │   ← methods
        │ + exit(plate, hours) : fee  │
        └─────────────────────────────┘
                 │
                 │ 1         *  has-a (composition/aggregation)
                 ▼
        ┌─────────────────────────────┐
        │        ParkingSlot          │
        ├─────────────────────────────┤
        │ - slot_type: string         │
        │ - vehicle: Vehicle | None   │
        ├─────────────────────────────┤
        │ + is_free() : bool          │
        │ + park(vehicle)             │
        └─────────────────────────────┘
```

### Relationship types
- `is-a` (inheritance): `Car is-a Vehicle`. Drawn as hollow triangle arrow: Car --▷ Vehicle
- `has-a` (composition): `ParkingLot has-many Slot`. Filled diamond + line.
- `uses-a` (dependency): `TicketUses uses PricingStrategy`. Dashed arrow.

### Mermaid class diagram
```mermaid
classDiagram
    class Vehicle {
        +license_plate: str
        +kind: str
        +park(slot)
    }
    class Car {
        +doors: int
    }
    class ParkingSlot {
        +slot_type: str
        -vehicle: Vehicle
        +is_free() bool
    }
    Vehicle <|-- Car
    ParkingSlot "1" --> "*" Vehicle : parks
```

Reading: `Car` inherits from `Vehicle`; `ParkingSlot` parks zero-or-more `Vehicle` objects.

---

## Step-by-Step LLD Method (Noun/Verb)

The fastest way to produce a class diagram is reading the problem statement and extracting entities.

```
1. READ requirements twice.
   Underline nouns (things) and verbs (actions).

2. NOUNS → classes
   "Parking lot has slots, vehicles, tickets, a pricing policy"
   → ParkingLot, ParkingSlot, Vehicle, Ticket, PricingPolicy

3. VERBS → methods
   "park a car", "exit and pay", "issue a ticket"
   → park(), exit(), pay(), issue_ticket()

4. RELATIONSHIPS → arrows
   Is-a?  Car is-a Vehicle
   Has-a? ParkingLot has-a ParkingSlot
   Uses-a? Ticket uses-a PricingPolicy

5. RESPONSIBILITY pass
   Does each class have ONE job? Resplit if any class does 2 unrelated things.

6. PATTERNS pass
   Where does behavior vary? → Strategy
   Where do things change?   → Observer / State
   Where do we create objects? → Factory
```

### Example: extraction from a sentence
> "A customer selects a product, inserts coins, and the machine dispenses it and returns change."

- Nouns: customer, product, coin, machine, change → Customer, Product, Coin, VendingMachine, Wallet/Change
- Verbs: selects, inserts, dispenses, returns → select(), insert_coin(), dispense(), return_change()
- Relationships: VendingMachine has-many Product slots; VendingMachine uses PaymentProcessor.

---

## Worked LLD: Parking Lot

### Requirements
- Several slot types: compact, large, electric.
- Assign nearest free slot of the right type.
- Ticket per parking: start time + slot.
- Pricing depends on vehicle type (Strategy pattern) and hours parked.
- Handle full lot gracefully.

### Class design
```python
from abc import ABC, abstractmethod
from datetime import datetime, timedelta


class VehicleType(ABC):
    @abstractmethod
    def allows(self, slot_type) -> bool: ...
    @abstractmethod
    def rate_per_hour(self) -> float: ...


class Car(VehicleType):
    def allows(self, slot_type):
        return slot_type in ("compact", "large")
    def rate_per_hour(self):
        return 50.0


class ElectricCar(VehicleType):
    def allows(self, slot_type):
        return slot_type in ("compact", "large", "electric")
    def rate_per_hour(self):
        return 80.0


class Truck(VehicleType):
    def allows(self, slot_type):
        return slot_type == "large"
    def rate_per_hour(self):
        return 120.0
```

```python
class ParkingSlot:
    def __init__(self, slot_id, slot_type):
        self.slot_id = slot_id
        self.slot_type = slot_type
        self.vehicle_type = None

    def park(self, vehicle_type: VehicleType):
        if not vehicle_type.allows(self.slot_type):
            raise ValueError("Vehicle not allowed in this slot type")
        if self.vehicle_type is not None:
            raise ValueError("Slot occupied")
        self.vehicle_type = vehicle_type

    def vacate(self):
        self.vehicle_type = None
```

```python
class Ticket:
    def __init__(self, ticket_id, slot_id, entry_time, vehicle_type):
        self.ticket_id = ticket_id
        self.slot_id = slot_id
        self.entry_time = entry_time
        self.vehicle_type = vehicle_type
        self.exit_time = None

    def close(self, exit_time):
        self.exit_time = exit_time

    def hours(self):
        delta = self.exit_time or datetime.now() - self.entry_time
        hours = delta.total_seconds() / 3600
        return max(1, int(hours) + (1 if hours % 1 else 0))
```

```python
class ParkingLot:
    def __init__(self, slots):
        self.slots = slots          # dict slot_id -> ParkingSlot
        self.tickets = {}           # ticket_id -> Ticket
        self.next_ticket = 1

    def _find_slot(self, vehicle_type):
        for slot in self.slots.values():
            if slot.vehicle_type is None and vehicle_type.allows(slot.slot_type):
                return slot
        return None          # full lot -> edge case

    def park(self, vehicle_type):
        slot = self._find_slot(vehicle_type)
        # NON-FUNCTIONAL REQUIREMENT: full lot must be handled, not crash
        if slot is None:
            raise ValueError("Parking lot is FULL")
        slot.park(vehicle_type)
        ticket = Ticket(self.next_ticket, slot.slot_id, datetime.now(), vehicle_type)
        self.next_ticket += 1
        self.tickets[ticket.ticket_id] = ticket
        return ticket

    def exit(self, ticket_id):
        ticket = self.tickets.pop(ticket_id, None)
        if ticket is None:
            raise ValueError("Unknown ticket")
        ticket.close(datetime.now())
        slot = self.slots[ticket.slot_id]
        slot.vacate()
        fee = ticket.hours() * ticket.vehicle_type.rate_per_hour()
        return fee
```

Key LLD points demonstrated: vehicle type as Strategy (rate varies), edge case handling (full lot, unknown ticket), alphabetical slot search ("nearest" by ordering), and responsibility split.

---

## Worked LLD: Library Management System

### Requirements
- Books with title, author, ISBN, copies.
- Members can borrow and return books.
- Track due dates; compute late fines.
- Determine if a book is available before lending.

```python
from datetime import datetime, timedelta


class Book:
    def __init__(self, isbn, title, author, total_copies):
        self.isbn = isbn
        self.title = title
        self.author = author
        self.total_copies = total_copies
        self.available = total_copies

    def borrow_copy(self):
        if self.available <= 0:
            raise ValueError("No copies available")
        self.available -= 1

    def return_copy(self):
        self.available += 1


class Member:
    def __init__(self, member_id, name, max_books=3):
        self.member_id = member_id
        self.name = name
        self.max_books = max_books
        self.borrowed = {}

    def can_borrow(self):
        return len(self.borrowed) < self.max_books


class Loan:
    LOAN_DAYS = 14
    DAILY_FINE = 5.0

    def __init__(self, book, member, due_date):
        self.book = book
        self.member = member
        self.due_date = due_date

    def fine_as_of(self, today):
        if today <= self.due_date:
            return 0.0
        days_overdue = (today - self.due_date).days
        return days_overdue * self.DAILY_FINE
```

```python
class Library:
    def __init__(self):
        self.books = {}          # isbn -> Book
        self.members = {}        # member_id -> Member
        self.loans = []          # active Loan objects

    def add_book(self, book):
        self.books[book.isbn] = book

    def add_member(self, member):
        self.members[member.member_id] = member

    def borrow(self, member_id, isbn):
        member = self.members.get(member_id)
        book = self.books.get(isbn)
        # Edge cases: missing entities
        if member is None:
            raise ValueError("Unknown member")
        if book is None:
            raise ValueError("Unknown book")
        # Edge cases: limits and availability
        if not member.can_borrow():
            raise ValueError("Member at borrowing limit")
        if book.available <= 0:
            raise ValueError("No copies available")
        # Prevent duplicate active loan for the same book by the same member
        if any(l.book.isbn == isbn and l.member.member_id == member_id for l in self.loans):
            raise ValueError("Member already holds this book")

        book.borrow_copy()
        due_date = datetime.now() + timedelta(days=Loan.LOAN_DAYS)
        loan = Loan(book, member, due_date)
        member.borrowed[isbn] = loan
        self.loans.append(loan)
        return loan

    def return_book(self, member_id, isbn):
        member = self.members.get(member_id)
        if member is None or isbn not in member.borrowed:
            raise ValueError("No active loan for this book")
        loan = member.borrowed.pop(isbn)
        self.loans.remove(loan)
        loan.book.return_copy()
        fine = loan.fine_as_of(datetime.now())
        return fine
```

Observations for the interview: the fine calculation is a separate concern (could be a Strategy), due-date rules are in one place (`Loan`), and edge cases (unknown member/book, previous loan, limit) guard every public method.

---

## Worked LLD: Vending Machine (State Machine)

### Requirements
- States: IDLE, SELECTING, DISPENSING.
- Insert money while selecting.
- Dispense only when enough money is inserted.
- Return change.
- Reject out-of-stock items.

The state machine is the classic State-pattern design. Each state is a class that decides what the machine does next.

```python
from abc import ABC, abstractmethod


class Inventory:
    def __init__(self, initial=None):
        self.items = initial or {}          # name -> (price, stock)

    def get(self, name):
        return self.items.get(name)

    def dispense(self, name):
        price, stock = self.items[name]
        if stock <= 0:
            raise ValueError("Item out of stock")
        self.items[name] = (price, stock - 1)
```

```python
class VendingMachineState(ABC):
    @abstractmethod
    def select(self, machine, item): ...
    @abstractmethod
    def insert(self, machine, amount): ...
    @abstractmethod
    def dispense(self, machine): ...
    @abstractmethod
    def refund(self, machine): ...


class IdleState(VendingMachineState):
    def select(self, machine, item):
        entry = machine.inventory.get(item)
        if entry is None:
            raise ValueError("Unknown item")
        machine.selected = item
        machine.price = entry[0]
        machine.state = SelectingState()
        return f"Item {item} selected, insert ₹{machine.price}"

    def insert(self, machine, amount):
        return "Select an item first"

    def dispense(self, machine):
        return "Select an item first"

    def refund(self, machine):
        return "Nothing to refund"


class SelectingState(VendingMachineState):
    def select(self, machine, item):
        return "Already selecting, insert money or dispense"

    def insert(self, machine, amount):
        machine.inserted += amount
        return f"Inserted ₹{machine.inserted}"

    def dispense(self, machine):
        if machine.inserted < machine.price:
            return f"Need ₹{machine.price - machine.inserted} more"
        try:
            machine.inventory.dispense(machine.selected)
        except ValueError as e:
            machine.state = IdleState()
            return str(e)
        change = machine.inserted - machine.price
        machine.inserted = 0
        machine.state = DispensingState(machine.selected, change)
        return f"Dispensing {machine.selected}, change ₹{change}"

    def refund(self, machine):
        amt = machine.inserted
        machine.inserted = 0
        machine.state = IdleState()
        return f"Refunded ₹{amt}"
```

```python
class DispensingState(VendingMachineState):
    def __init__(self, item, change):
        self.item = item
        self.change = change

    def dispense(self, machine):
        machine.state = IdleState()
        return f"Here is your {self.item}"

    def select(self, machine, item):
        return "Please collect your item first"

    def insert(self, machine, amount):
        return "Collect item first"

    def refund(self, machine):
        return "Item already dispensed"


class VendingMachine:
    def __init__(self, inventory):
        self.inventory = inventory
        self.state = IdleState()
        self.selected = None
        self.price = 0
        self.inserted = 0
```

The benefit of the State pattern is that every transition is explicit, so you cannot accidentally dispense before enough money is inserted. Adding a new state (e.g., MAINTENANCE) does not touch existing states, which is Open/Closed in action.

---

## Design Patterns for LLD Answers

LLD interviews commonly reward recognizing the right pattern. These five cover most machine-design problems.

### 1. Strategy (pricing, payments)
```python
class PricingStrategy(ABC):
    @abstractmethod
    def compute(self, vehicle_type, hours): ...

class HourlyPricing(PricingStrategy):
    def compute(self, vehicle_type, hours):
        return hours * vehicle_type.rate_per_hour()

class DynamicPricing(PricingStrategy):
    def compute(self, vehicle_type, hours):
        base = hours * vehicle_type.rate_per_hour()
        return base * 1.5 if hours < 1 else base
```
Use Strategy whenever a behavior varies (pricing, discount, notification channel) and you want to swap it at runtime without editing callers.

### 2. Observer (notifications)
```python
class Subject:
    def __init__(self):
        self.observers = []

    def attach(self, observer):
        self.observers.append(observer)

    def notify(self, event):
        for obs in self.observers:
            obs.update(event)

class EmailNotifier:
    def update(self, event):
        print("Email:", event)

class SmsNotifier:
    def update(self, event):
        print("SMS:", event)

subject = Subject()
subject.attach(EmailNotifier())
subject.attach(SmsNotifier())
subject.notify("book due")
```
Use Observer when many things must react to one change (e.g., new stock, overdue book, tweet posted).

### 3. Factory (vehicle types)
```python
class VehicleFactory:
    @staticmethod
    def create(kind):
        if kind == "car":
            return Car()
        if kind == "electric":
            return ElectricCar()
        if kind == "truck":
            return Truck()
        raise ValueError(f"Unknown vehicle type {kind}")

car = VehicleFactory.create("car")
```
Use Factory when constructing an object based on a type string, centralizing creation logic and keeping callers decoupled from concrete classes.

### 4. Singleton (config/logger)
```python
class Config:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.settings = {}
        return cls._instance

    def set(self, key, value):
        self.settings[key] = value

    def get(self, key, default=None):
        return self.settings.get(key, default)

a = Config()
b = Config()
assert a is b   # same instance everywhere
```
Use Singleton for a single shared resource like a logger or global config. In interview, mention it is controversial—dependency injection can achieve the same goal more testably.

### 5. State machine (vending machine, order status)
Covered in the vending machine above. Use it when an object changes behavior based on its current state and you want to encode legal transitions explicitly.

---

## Interview Q&As

### Q1: What is Low-Level Design and when is it used?
**Answer:** LLD turns an HLD component into concrete classes, methods, and relationships. It is used to design the internal object model of a single service (e.g., the ParkingLot, a payment module) using OOP, SOLID, and design patterns. HLD says "there is a payment service"; LLD says "PaymentService has a Strategy-pattern pricing controller."

### Q2: How is LLD different from HLD?
**Answer:** HLD is about components, data flow, and scalability across machines (load balancers, DBs, queues). LLD is about the class model inside one service: responsibilities, methods, relationships (has-a/is-a/uses-a), and patterns. HLD answers "what components?"; LLD answers "what classes and how do they interact in code?"

### Q3: How do you identify classes from a problem statement?
**Answer:** Read the text and highlight nouns (they become classes) and verbs (they become methods). Then group related attributes and behaviors, apply Single Responsibility to split "god classes", and add relationships via is-a/has-a/uses-a.

### Q4: What relationships exist between classes?
**Answer:** is-a (inheritance), has-a (composition/aggregation where one object owns or references another), uses-a (dependency where one method needs another object). Multiplicity matters (1-to-1, 1-to-many).

### Q5: Which pattern solves "behavior varies per vehicle type"?
**Answer:** Strategy. Encapsulate each pricing/vehicle behavior in its own class implementing a common interface so callers can swap behavior without editing them (Open/Closed).

### Q6: Why use the State pattern for a vending machine?
**Answer:** The machine behaves differently in IDLE, SELECTING, and DISPENSING. Encoding each state as a class makes transitions explicit, prevents illegal actions (dispensing without coins), and keeps new states addable without touching existing ones.

### Q7: How do you handle a full parking lot?
**Answer:** This is a core edge case. `park()` returns/raises a "FULL" signal (a result object or exception) rather than crashing. Optionally introduce a `FullStatus`/reservation queue. Interviewers check that you think about exhaustion of capacity, not just the happy path.

### Q8: What is "empty/null handling" in LLD and why does it matter?
**Answer:** Every public method must handle missing data: unknown member/book, a slot with no vehicle, a ticket that does not exist. Guard clauses (raise or return a default) prevent AttributeError surprises and show production thinking.

### Q9: What is encapsulation and how is it shown in LLD?
**Answer:** Hide internal state behind a public API. Attributes are private, mutated only through methods that enforce invariants (e.g., `slot.vehicle_type` is only changed by `park()`/`vacate()`, so a slot can never become inconsistently free).

### Q10: When should you NOT over-engineering an LLD?
**Answer:** For a small or short-lived module, heavy Strategy/State hierarchies are ceremony. Start with simple, readable classes; introduce patterns when behavior actually varies or a new requirement is clearly coming. Interviewers value knowing when the simple solution is correct.

---

## Common Mistakes to Avoid

```python
# ❌ Mistake 1: God class doing inventory + pricing + ticketing + notifications
class ParkingLot:
    def park(self): ...
    def compute_fee(self): ...      # pricing belongs in a Strategy
    def send_ticket_email(self): ... # notification belongs in an Observer

# ✅ Split: ParkingLot (slots), PricingStrategy, Ticket, Notifier

# ❌ Mistake 2: Returning raw None and letting callers crash on it
def find_slot(vehicle):
    return find_free_slot()   # could be None -> caller does slot.park()

# ✅ Return a clear FULL signal / raise, and handle it at the boundary

# ❌ Mistake 3: Leaking implementation (returning internal data structures)
def get_slots(self):
    return self.slots   # caller mutates the internals directly

# ✅ Return a copy / expose behavior methods instead

# ❌ Mistake 4: Ignoring edge cases (full lot, unknown ticket, zero stock)
# ✅ Always guard: empty collections, full capacity, missing keys

# ❌ Mistake 5: Hard-coding relationships instead of using patterns
def rate(vehicle):
    if vehicle.kind == "car": return 50
    elif vehicle.kind == "truck": return 120   # violates Open/Closed

# ✅ Strategy pattern: each vehicle type knows its own rate

# ❌ Mistake 6: Not separating is-a vs has-a
# A ParkingSlot is NOT a Vehicle. Favor composition (has-a) over
# deep inheritance, which is fragile and violates Liskov Substitution.
```

---

## Exercises

1. **Extend Parking Lot:** add `reservation()` so a user can book a slot in advance. Decide where reservation state lives and whether it is a new class.
2. **E-parking receipts:** add an `EmailNotifier` that reacts to ticket creation (Observer). Hook it into `ParkingLot.park()`.
3. **Library + Strategy:** replace the hard-coded `LIKE` fixed fine with a `FineStrategy` that supports "per-day" and "flat" fine types.
4. **Vending machine + new state:** add a `MAINTENANCE` state that blocks all sales. Show that other states need no changes.
5. **Draw the class diagram** for a small `CoffeeShop` (menu items, orders, payments, barista) using UML notation in a code block or mermaid.

---

## Summary

```
LLD = object model inside one service
HLD = components and data flow across services

LLD method: read → nouns→classes → verbs→methods
           → relationships (has-a/is-a/uses-a) → patterns

Patterns used in LLD:
  Strategy   → pricing, payments, behavior varies
  Observer   → notifications, event reactions
  Factory    → creating types from a kind/string
  Singleton  → shared config / logger
  State      → vending machine, order lifecycle

Guard every method against:
  empty/null data, full capacity, unknown keys

Interview tip: always handle full park / out-of-stock / unknown
ticket edge cases and split responsibilities into focused classes.
```

---

## Next
Proceed to `04-hld-basics.md` to scale these object-level designs up into component-level architectures with load balancers, databases, caching, and queues.
