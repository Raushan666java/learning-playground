# Design Patterns

---

## Learning Objectives
- Understand 23 GoF patterns
- Learn Creational, Structural, Behavioral
- Know when to use each pattern

---

## Creational Patterns

### 1. Singleton
```
Ensure only one instance exists

Use: Database connection, Logger
```

```python
class Singleton:
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

# Usage
db1 = Singleton()
db2 = Singleton()
print(db1 is db2)  # True
```

### 2. Factory
```
Create objects without specifying exact class

Use: Payment gateway, Notification system
```

```python
from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def pay(self, amount):
        pass

class CreditCard(Payment):
    def pay(self, amount):
        return f"Paid ${amount} via Credit Card"

class UPI(Payment):
    def pay(self, amount):
        return f"Paid ${amount} via UPI"

class PaymentFactory:
    @staticmethod
    def create_payment(method):
        if method == "credit":
            return CreditCard()
        elif method == "upi":
            return UPI()

# Usage
payment = PaymentFactory.create_payment("credit")
print(payment.pay(100))  # Paid $100 via Credit Card
```

### 3. Builder
```
Construct complex objects step by step

Use: Building HTML, Config objects
```

```python
class QueryBuilder:
    def __init__(self):
        self.table = ""
        self.conditions = []
        self.columns = ["*"]
    
    def select(self, *columns):
        self.columns = columns
        return self
    
    def from_table(self, table):
        self.table = table
        return self
    
    def where(self, condition):
        self.conditions.append(condition)
        return self
    
    def build(self):
        query = f"SELECT {', '.join(self.columns)} FROM {self.table}"
        if self.conditions:
            query += " WHERE " + " AND ".join(self.conditions)
        return query

# Usage
query = (QueryBuilder()
    .select("id", "name")
    .from_table("users")
    .where("age > 18")
    .where("status = 'active'")
    .build())
```

---

## Structural Patterns

### 4. Adapter
```
Convert interface of class into another interface

Use: Third-party API integration
```

```python
class OldPayment:
    def make_payment(self, amount):
        return f"Old payment: ${amount}"

class NewPayment:
    def pay(self, amount):
        return f"New payment: ${amount}"

class PaymentAdapter:
    def __init__(self, old_payment):
        self.old_payment = old_payment
    
    def pay(self, amount):
        return self.old_payment.make_payment(amount)

# Usage
old = OldPayment()
adapter = PaymentAdapter(old)
print(adapter.pay(100))  # Old payment: $100
```

### 5. Decorator
```
Add behavior to object dynamically

Use: Logging, Caching, Authentication
```

```python
import functools

def log_execution(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__}")
        result = func(*args, **kwargs)
        print(f"Called {func.__name__}")
        return result
    return wrapper

def cache_result(func):
    cache = {}
    @functools.wraps(func)
    def wrapper(*args):
        if args not in cache:
            cache[args] = func(*args)
        return cache[args]
    return wrapper

@log_execution
@cache_result
def expensive_calculation(n):
    return sum(i * i for i in range(n))

# Usage
result = expensive_calculation(1000)
```

### 6. Proxy
```
Control access to original object

Use: Lazy loading, Access control, Caching
```

```python
class RealDatabase:
    def query(self, sql):
        return f"Result for: {sql}"

class DatabaseProxy:
    def __init__(self):
        self._real_db = None
        self._cache = {}
    
    def query(self, sql):
        if sql in self._cache:
            return self._cache[sql]
        
        if self._real_db is None:
            self._real_db = RealDatabase()
        
        result = self._real_db.query(sql)
        self._cache[sql] = result
        return result

# Usage
db = DatabaseProxy()
print(db.query("SELECT * FROM users"))
print(db.query("SELECT * FROM users"))  # From cache
```

---

## Behavioral Patterns

### 7. Observer
```
Notify dependents when object changes

Use: Event systems, Notifications
```

```python
class EventEmitter:
    def __init__(self):
        self._listeners = {}
    
    def on(self, event, callback):
        if event not in self._listeners:
            self._listeners[event] = []
        self._listeners[event].append(callback)
    
    def emit(self, event, data):
        if event in self._listeners:
            for callback in self._listeners[event]:
                callback(data)

# Usage
emitter = EventEmitter()
emitter.on("user_created", lambda user: print(f"Welcome {user}!"))
emitter.on("user_created", lambda user: send_email(user))
emitter.emit("user_created", "John")
```

### 8. Strategy
```
Define family of algorithms, make them interchangeable

Use: Sorting, Authentication, Pricing
```

```python
from abc import ABC, abstractmethod

class SortStrategy(ABC):
    @abstractmethod
    def sort(self, data):
        pass

class BubbleSort(SortStrategy):
    def sort(self, data):
        return sorted(data)

class QuickSort(SortStrategy):
    def sort(self, data):
        return sorted(data)

class Sorter:
    def __init__(self, strategy: SortStrategy):
        self._strategy = strategy
    
    def sort(self, data):
        return self._strategy.sort(data)

# Usage
sorter = Sorter(BubbleSort())
print(sorter.sort([3, 1, 4, 1, 5]))
```

### 9. Command
```
Encapsulate request as object

Use: Undo/Redo, Queue, Transactions
```

```python
class Command:
    def execute(self):
        pass
    
    def undo(self):
        pass

class TextEditor:
    def __init__(self):
        self.text = ""
    
    def insert(self, text):
        self.text += text
    
    def delete(self, length):
        self.text = self.text[:-length]

class InsertCommand(Command):
    def __init__(self, editor, text):
        self.editor = editor
        self.text = text
    
    def execute(self):
        self.editor.insert(self.text)
    
    def undo(self):
        self.editor.delete(len(self.text))

# Usage
editor = TextEditor()
cmd = InsertCommand(editor, "Hello")
cmd.execute()
print(editor.text)  # Hello
cmd.undo()
print(editor.text)  # (empty)
```

---

## Interview Questions

### Q1: Singleton — Thread safe?
**Answer:** Use double-checked locking or metaclass.

**Thread-safe Singleton Implementation:**
```python
import threading

class ThreadSafeSingleton:
    _instance = None
    _lock = threading.Lock()
    
    def __new__(cls):
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
        return cls._instance
```

**Interview tip:** Mention double-checked locking pattern.

### Q2: Factory vs Builder?
**Answer:** Factory creates single object. Builder constructs complex object step by step.

**Real-world examples:**
- Factory: Payment gateway (CreditCard, UPI, PayPal)
- Builder: Building a house (walls, roof, furniture)

### Q3: When to use Strategy pattern?
**Answer:** When you have multiple algorithms and want to switch at runtime.

**Real-world examples:**
- Sorting: Switch between bubble sort, quick sort
- Authentication: Switch between JWT, OAuth, API key
- Pricing: Different pricing algorithms for different users

### Q4: Observer vs Pub/Sub?
**Answer:** Observer is synchronous. Pub/Sub is asynchronous with message broker.

**Comparison:**
```
Observer:
- Direct communication
- Synchronous
- Tight coupling

Pub/Sub:
- Via message broker
- Asynchronous
- Loose coupling
```

### Q5: Real-world example of Adapter?
**Answer:** Python's `json.dumps()` adapts Python objects to JSON format.

**Other examples:**
- Power adapter: Converts 220V to 5V
- Card reader: Adapts SD card to USB
- Payment adapter: Adapts old payment system to new interface

### Q6: When to use Decorator pattern?
**Answer:** When you need to add responsibilities dynamically without subclassing.

**Real-world examples:**
- Adding logging to functions
- Adding caching to API calls
- Adding authentication to endpoints

### Q7: What is the difference between Adapter and Proxy?
**Answer:**
- Adapter: Converts interface to another interface
- Proxy: Controls access to original object

### Q8: When to use Command pattern?
**Answer:** When you need to encapsulate requests as objects for undo/redo, queuing, or logging.

**Real-world examples:**
- Text editor undo/redo
- Transaction rollback
- Task queue

### Q9: What is the difference between Factory and Abstract Factory?
**Answer:**
- Factory: Creates single product
- Abstract Factory: Creates families of related products

### Q10: How to implement Observer in Python?
**Answer:** Use callback functions or `blinker` library for signal-based observer.

---

## Summary

```
Pattern Type    Patterns
────────────────────────────
Creational      Singleton, Factory, Builder
Structural      Adapter, Decorator, Proxy
Behavioral      Observer, Strategy, Command

Key Takeaway: Use patterns to solve common design problems
```

