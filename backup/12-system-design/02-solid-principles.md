# SOLID Principles

---

## Learning Objectives
- Understand 5 SOLID principles
- Learn how to apply them
- Know common violations

---

## S — Single Responsibility Principle

```
A class should have only one reason to change

Bad: User class handles auth + database + email
Good: Separate classes for each responsibility
```

### Bad Example
```python
class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email
    
    def save_to_database(self):
        # Database logic
        pass
    
    def send_email(self):
        # Email logic
        pass
    
    def authenticate(self):
        # Auth logic
        pass
```

### Good Example
```python
class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email

class UserRepository:
    def save(self, user):
        # Database logic
        pass

class EmailService:
    def send_welcome(self, user):
        # Email logic
        pass

class AuthService:
    def authenticate(self, user):
        # Auth logic
        pass
```

---

## O — Open/Closed Principle

```
Open for extension, closed for modification

Bad: Modify existing code to add new feature
Good: Extend via inheritance or composition
```

### Bad Example
```python
class PaymentProcessor:
    def process(self, method, amount):
        if method == "credit":
            return self.process_credit(amount)
        elif method == "debit":
            return self.process_debit(amount)
        # Add new method = modify existing code
```

### Good Example
```python
from abc import ABC, abstractmethod

class PaymentMethod(ABC):
    @abstractmethod
    def pay(self, amount):
        pass

class CreditCard(PaymentMethod):
    def pay(self, amount):
        return f"Paid ${amount} via Credit Card"

class UPI(PaymentMethod):
    def pay(self, amount):
        return f"Paid ${amount} via UPI"

class Crypto(PaymentMethod):
    def pay(self, amount):
        return f"Paid ${amount} via Crypto"

# Adding new payment method = add new class (no modification)
```

---

## L — Liskov Substitution Principle

```
Subtypes must be substitutable for their base types

Bad: Square inherits from Rectangle but breaks behavior
Good: Ensure subtypes maintain contract
```

### Bad Example
```python
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height
    
    def set_width(self, width):
        self.width = width
    
    def set_height(self, height):
        self.height = height

class Square(Rectangle):
    def set_width(self, width):
        self.width = width
        self.height = width  # Breaks Rectangle behavior
    
    def set_height(self, height):
        self.width = height
        self.height = height

# Problem: Square.set_width(5) also changes height
```

### Good Example
```python
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height
    
    def area(self):
        return self.width * self.height

class Square(Shape):
    def __init__(self, side):
        self.side = side
    
    def area(self):
        return self.side * self.side

# Both implement Shape interface correctly
```

---

## I — Interface Segregation Principle

```
Clients shouldn't force to depend on methods they don't use

Bad: One fat interface with many methods
Good: Multiple small, specific interfaces
```

### Bad Example
```python
class Worker:
    def work(self):
        pass
    
    def eat(self):
        pass
    
    def sleep(self):
        pass

# Robot class forced to implement eat() and sleep()
class Robot(Worker):
    def work(self):
        return "Working"
    
    def eat(self):
        raise NotImplementedError("Robots don't eat")
    
    def sleep(self):
        raise NotImplementedError("Robots don't sleep")
```

### Good Example
```python
from abc import ABC, abstractmethod

class Workable(ABC):
    @abstractmethod
    def work(self):
        pass

class Feedable(ABC):
    @abstractmethod
    def eat(self):
        pass

class Sleepable(ABC):
    @abstractmethod
    def sleep(self):
        pass

class Human(Workable, Feedable, Sleepable):
    def work(self):
        return "Working"
    
    def eat(self):
        return "Eating"
    
    def sleep(self):
        return "Sleeping"

class Robot(Workable):
    def work(self):
        return "Working"
```

---

## D — Dependency Inversion Principle

```
High-level modules shouldn't depend on low-level modules
Both should depend on abstractions

Bad: UserService depends on MySQLDatabase
Good: UserService depends on Database interface
```

### Bad Example
```python
class MySQLDatabase:
    def query(self, sql):
        return "MySQL result"

class UserService:
    def __init__(self):
        self.db = MySQLDatabase()  # Tight coupling
    
    def get_user(self, id):
        return self.db.query(f"SELECT * FROM users WHERE id = {id}")
```

### Good Example
```python
from abc import ABC, abstractmethod

class Database(ABC):
    @abstractmethod
    def query(self, sql):
        pass

class MySQLDatabase(Database):
    def query(self, sql):
        return "MySQL result"

class PostgreSQLDatabase(Database):
    def query(self, sql):
        return "PostgreSQL result"

class UserService:
    def __init__(self, db: Database):
        self.db = db  # Loose coupling
    
    def get_user(self, id):
        return self.db.query(f"SELECT * FROM users WHERE id = {id}")

# Usage
service = UserService(MySQLDatabase())
# OR
service = UserService(PostgreSQLDatabase())
```

---

## Interview Questions

### Q1: What is SOLID?
**Answer:** 5 principles for writing maintainable, scalable code: Single Responsibility, Open/Closed, Liskov Substitution, Interface Segregation, Dependency Inversion.

### Q2: Why Single Responsibility?
**Answer:** Changes in one responsibility don't affect others. Easier to test and maintain.

### Q3: Open/Closed in real world?
**Answer:** Use abstract base classes, plugins, decorators to extend without modification.

### Q4: Liskov Substitution example?
**Answer:** All subclasses of Animal should be able to `speak()`. If a subclass throws exception, it violates LSP.

### Q5: Dependency Inversion benefit?
**Answer:** Easy to swap implementations (MySQL → PostgreSQL), easier to test with mocks.

### Q6: Can you give a real-world example of each principle you have used?
**Answer:**
- **SRP:** Split a fat `ReportGenerator` into `ReportDataFetcher`, `ReportFormatter`, `ReportPrinter`.
- **OCP:** Plugin architecture — add new payment gateways by adding new classes, not editing `process()`.
- **LSP:** All transport types implement a `Transport` interface so a `RoutePlanner` works with car/bike/bus interchangeably.
- **ISP:** A `ScannerPrinter` interface made of `Scanner` and `Printer` interfaces so a fax-only device isn't forced.
- **DIP:** Service classes take a `Database` interface via constructor injection (dependency injection) instead of instantiating a concrete DB.

### Q7: What's the difference between Liskov and Dependency Inversion?
**Answer:** LSP is about inheritance correctness (subtypes must be substitutable). DIP is about dependency direction (depend on abstractions, inject concrete implementations).

### Q8: How does dependency injection relate to DIP?
**Answer:** Dependency Injection is a technique to implement DIP — you inject dependencies (via constructor, setter, or framework) rather than creating them inside the class.

### Q9: Which Python constructs help implement SOLID?
**Answer:** Abstract Base Classes (`abc.ABC`, `@abstractmethod`), interfaces/protocols, dependency injection, factory pattern, strategy pattern.

### Q10: Is SOLID always appropriate?
**Answer:** No. For small scripts or prototypes, strict SOLID adds ceremony. Apply it where the code will grow, be tested, and change frequently. Balance pragmatism with design.

---

## Common SOLID Violations & Fixes

```python
# ❌ SRP violation: God class doing everything
class Order:
    def validate(self): ...
    def save_db(self): ...
    def send_email(self): ...
    def generate_invoice(self): ...

# ✅ Split into Order, OrderRepository, NotificationService, InvoiceService

# ❌ OCP violation: if/elif for each new type
def process(payment: str):
    if payment == "card": ...
    elif payment == "upi": ...
    elif payment == "crypto": ...  # Requires editing function

# ✅ Use a PaymentMethod interface + registry/dict dispatch

# ❌ LSP violation: Square extends Rectangle
class Square(Rectangle):
    def set_width(self, w):
        self.width = self.height = w  # breaks client's assumption

# ✅ Prefer composition or separate Shape classes

# ❌ ISP violation: worker interface with methods some clients don't need
# ✅ Split into Workable, Feedable, Sleepable

# ❌ DIP violation: new-ing up dependencies inside class
class Service:
    def __init__(self):
        self.db = MySQLDatabase()  # hard-coded

# ✅ Inject: def __init__(self, db: Database):
```

---

## Quick Reference Card

```
SOLID principle → ask yourself:
S: Does this class have ONE job? (one reason to change)
O: Can I add a feature WITHOUT editing existing code?
L: Would every subclass work where the parent is used?
I: Does this interface force unused methods on clients?
D: Do high-level modules depend on abstractions, not concretions?
```

---

## Summary

```
Principle              Key Idea
────────────────────────────────────
Single Responsibility  One class, one job
Open/Closed            Extend, don't modify
Liskov Substitution    Subtypes must work
Interface Segregation  Small, specific interfaces
Dependency Inversion   Depend on abstractions

Interview tip: For AI/ML roles, connect SOLID to:
- Base-model/strategy pattern for model swapping (DIP)
- Feature extractors as pluggable components (OCP)
- Data-loading split from model/pipeline (SRP)
```
