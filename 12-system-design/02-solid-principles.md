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
**Answer:** 5 principles for writing maintainable, scalable code.

### Q2: Why Single Responsibility?
**Answer:** Changes in one responsibility don't affect others. Easier to test and maintain.

### Q3: Open/Closed in real world?
**Answer:** Use abstract base classes, plugins, decorators to extend without modification.

### Q4: Liskov Substitution example?
**Answer:** All subclasses of Animal should be able to `speak()`. If a subclass throws exception, it violates LSP.

### Q5: Dependency Inversion benefit?
**Answer:** Easy to swap implementations (MySQL → PostgreSQL), easier to test with mocks.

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
```
