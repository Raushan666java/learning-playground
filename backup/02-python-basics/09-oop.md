# Python Object-Oriented Programming (OOP)

---

## Learning Objectives
- Understand OOP concepts
- Master classes and objects
- Learn inheritance and polymorphism
- Practice with real examples

---

## 1. What is OOP?

Object-Oriented Programming is a programming paradigm that organizes code into objects.

```python
# Class (Blueprint)
class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def bark(self):
        return f"{self.name} says Woof!"

# Object (Instance)
dog = Dog("Buddy", 3)
print(dog.bark())  # Buddy says Woof!
```

---

## 2. Classes and Objects

### Class Definition
```python
class Person:
    # Class attribute
    species = "Human"
    
    def __init__(self, name, age):
        # Instance attributes
        self.name = name
        self.age = age
    
    def greet(self):
        return f"Hello, I'm {self.name} and I'm {self.age} years old"

# Create objects
person1 = Person("Raushan", 25)
person2 = Person("John", 30)

print(person1.greet())  # Hello, I'm Raushan and I'm 25 years old
print(person2.greet())  # Hello, I'm John and I'm 30 years old
```

### Instance vs Class Attributes
```python
class Dog:
    # Class attribute (shared by all instances)
    species = "Canine"
    
    def __init__(self, name):
        # Instance attribute (unique to each instance)
        self.name = name

dog1 = Dog("Buddy")
dog2 = Dog("Max")

print(dog1.species)  # Canine
print(dog2.species)  # Canine
print(dog1.name)     # Buddy
print(dog2.name)     # Max
```

---

## 3. Methods

### Instance Methods
```python
class Calculator:
    def __init__(self):
        self.result = 0
    
    def add(self, value):
        self.result += value
        return self  # Enable method chaining
    
    def subtract(self, value):
        self.result -= value
        return self
    
    def get_result(self):
        return self.result

calc = Calculator()
calc.add(5).add(3).subtract(2)  # Method chaining
print(calc.get_result())  # 6
```

### Class Methods
```python
class Student:
    count = 0
    
    def __init__(self, name):
        self.name = name
        Student.count += 1
    
    @classmethod
    def get_count(cls):
        return cls.count

s1 = Student("Raushan")
s2 = Student("John")
print(Student.get_count())  # 2
```

### Static Methods
```python
class MathUtils:
    @staticmethod
    def add(a, b):
        return a + b
    
    @staticmethod
    def multiply(a, b):
        return a * b

print(MathUtils.add(3, 5))       # 8
print(MathUtils.multiply(3, 5))  # 15
```

---

## 4. Encapsulation

### Private Attributes
```python
class BankAccount:
    def __init__(self, balance):
        self.__balance = balance  # Private attribute
    
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
    
    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
    
    def get_balance(self):
        return self.__balance

account = BankAccount(1000)
account.deposit(500)
account.withdraw(200)
print(account.get_balance())  # 1300
# print(account.__balance)  # ❌ AttributeError
```

### Getters and Setters
```python
class Person:
    def __init__(self, name):
        self.__name = name
    
    @property
    def name(self):
        return self.__name
    
    @name.setter
    def name(self, value):
        if not value:
            raise ValueError("Name cannot be empty")
        self.__name = value

person = Person("Raushan")
print(person.name)  # Raushan
person.name = "John"
print(person.name)  # John
```

---

## 5. Inheritance

### Basic Inheritance
```python
class Animal:
    def __init__(self, name):
        self.name = name
    
    def speak(self):
        return "Some sound"

class Dog(Animal):
    def speak(self):
        return "Woof!"

class Cat(Animal):
    def speak(self):
        return "Meow!"

dog = Dog("Buddy")
cat = Cat("Whiskers")

print(dog.speak())  # Woof!
print(cat.speak())  # Meow!
```

### super() Function
```python
class Parent:
    def __init__(self, name):
        self.name = name
    
    def greet(self):
        return f"Hello, I'm {self.name}"

class Child(Parent):
    def __init__(self, name, age):
        super().__init__(name)  # Call parent constructor
        self.age = age
    
    def greet(self):
        parent_greeting = super().greet()
        return f"{parent_greeting} and I'm {self.age} years old"

child = Child("Raushan", 25)
print(child.greet())  # Hello, I'm Raushan and I'm 25 years old
```

### Multiple Inheritance
```python
class Flyer:
    def fly(self):
        return "Flying"

class Swimmer:
    def swim(self):
        return "Swimming"

class Duck(Flyer, Swimmer):
    def quack(self):
        return "Quack!"

duck = Duck()
print(duck.fly())    # Flying
print(duck.swim())   # Swimming
print(duck.quack())  # Quack!
```

---

## 6. Polymorphism

```python
class Shape:
    def area(self):
        raise NotImplementedError

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    
    def area(self):
        return 3.14159 * self.radius ** 2

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height
    
    def area(self):
        return self.width * self.height

# Polymorphism in action
shapes = [Circle(5), Rectangle(4, 6)]

for shape in shapes:
    print(f"Area: {shape.area()}")
# Area: 78.53975
# Area: 24
```

---

## 7. Magic Methods

### __str__ and __repr__
```python
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def __str__(self):
        return f"{self.name} ({self.age})"
    
    def __repr__(self):
        return f"Person('{self.name}', {self.age})"

person = Person("Raushan", 25)
print(str(person))   # Raushan (25)
print(repr(person))  # Person('Raushan', 25)
```

### __len__
```python
class Collection:
    def __init__(self):
        self.items = []
    
    def __len__(self):
        return len(self.items)
    
    def add(self, item):
        self.items.append(item)

collection = Collection()
collection.add(1)
collection.add(2)
collection.add(3)
print(len(collection))  # 3
```

### __eq__
```python
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

p1 = Point(1, 2)
p2 = Point(1, 2)
p3 = Point(3, 4)

print(p1 == p2)  # True
print(p1 == p3)  # False
```

---

## 8. Real-World Examples

### Example 1: Bank Account
```python
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.__balance = balance
        self.__transactions = []
    
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self.__balance += amount
        self.__transactions.append(("deposit", amount))
        return self.__balance
    
    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self.__balance:
            raise ValueError("Insufficient funds")
        self.__balance -= amount
        self.__transactions.append(("withdrawal", amount))
        return self.__balance
    
    def get_balance(self):
        return self.__balance
    
    def get_statement(self):
        return self.__transactions.copy()

account = BankAccount("Raushan", 1000)
account.deposit(500)
account.withdraw(200)
print(account.get_balance())  # 1300
print(account.get_statement())  # [('deposit', 500), ('withdrawal', 200)]
```

### Example 2: Library System
```python
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_available = True
    
    def checkout(self):
        if not self.is_available:
            return False
        self.is_available = False
        return True
    
    def return_book(self):
        self.is_available = True

class Library:
    def __init__(self):
        self.books = []
    
    def add_book(self, book):
        self.books.append(book)
    
    def checkout_book(self, title):
        for book in self.books:
            if book.title == title and book.is_available:
                book.checkout()
                return True
        return False
    
    def return_book(self, title):
        for book in self.books:
            if book.title == title and not book.is_available:
                book.return_book()
                return True
        return False
    
    def get_available_books(self):
        return [book for book in self.books if book.is_available]

library = Library()
library.add_book(Book("Python 101", "John"))
library.add_book(Book("Data Science", "Jane"))
library.checkout_book("Python 101")
print(len(library.get_available_books()))  # 1
```

---

## 9. Exercises

### Exercise 1: Student Class
```python
# Create a Student class with:
# - name, grade attributes
# - is_passing() method (grade >= 60)
# - __str__ method

class Student:
    # Write your code here
    pass
```

### Exercise 2: Inheritance
```python
# Create Animal, Dog, Cat classes
# - Animal has speak() method
# - Dog and Cat override speak()

class Animal:
    # Write your code here
    pass
```

### Exercise 3: Calculator
```python
# Create a Calculator class with:
# - add, subtract, multiply, divide methods
# - get_result() method
# - Method chaining

class Calculator:
    # Write your code here
    pass
```

---

## 10. Interview Questions

### Q1: What is the difference between a class and an object?
**Answer:**
- Class: Blueprint for creating objects
- Object: Instance of a class

```python
class Dog:  # Class
    pass

my_dog = Dog()  # Object
```

### Q2: What is encapsulation?
**Answer:**
Hiding internal state and requiring access through methods.

```python
class BankAccount:
    def __init__(self):
        self.__balance = 0  # Private
    
    def deposit(self, amount):
        self.__balance += amount
```

### Q3: What is inheritance?
**Answer:**
Creating new class from existing class.

```python
class Parent:
    def greet(self):
        return "Hello"

class Child(Parent):
    pass

child = Child()
print(child.greet())  # Hello
```

### Q4: What is polymorphism?
**Answer:**
Same interface, different implementations.

```python
class Dog:
    def speak(self):
        return "Woof!"

class Cat:
    def speak(self):
        return "Meow!"

for animal in [Dog(), Cat()]:
    print(animal.speak())
```

### Q5: What is the __init__ method?
**Answer:**
Constructor method called when creating an object.

```python
class Person:
    def __init__(self, name):
        self.name = name

person = Person("Raushan")
```

### Q6: What is the difference between `__str__` and `__repr__`?
**Answer:**
`__str__` is the human-friendly string shown by `print()`. `__repr__` is the unambiguous developer string, ideally able to reconstruct the object, used in the REPL/debugging.

### Q7: What is MRO (Method Resolution Order) and why does it matter?
**Answer:**
MRO is the order Python searches for methods in inheritance (C3 linearization). Important in multiple inheritance to determine which method runs. Access via `ClassName.__mro__`.

### Q8: How do you implement an abstract class / interface in Python?
**Answer:**
Use `abc` module: `class Shape(ABC):` with `@abstractmethod`.

```python
from abc import ABC, abstractmethod
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass
# Shape() → TypeError (can't instantiate abstract)
```

### Q9: What is method overloading in Python and is it supported?
**Answer:**
Python does not support compile-time overloading. Use default args, `*args/**kwargs`, or dispatch inside a single method.

### Q10: What is the difference between `==` and `is`?
**Answer:**
`==` checks value equality (can be customized with `__eq__`). `is` checks identity (same object). For small/immutable objects CPython may intern, but don't rely on it.

### Q11: What is method chaining and how is it implemented?
**Answer:**
Returning `self` from methods lets you call them in sequence, e.g., `calc.add(5).add(3)`. Common in builders/fluent APIs.

### Q12: When would you use a dataclass over a regular class?
**Answer:**
Dataclasses auto-generate `__init__`, `__repr__`, `__eq__` for simple data holders — less boilerplate than hand-writing them.

```python
from dataclasses import dataclass
@dataclass
class Point:
    x: int
    y: int
```

---

## 11. Common Mistakes to Avoid

```python
# ❌ Mistake 1: Forgetting `self` as first param of instance methods
def greet():      # TypeError on call — missing self
    ...

# ❌ Mistake 2: Using mutable default for attributes shared across instances
class Bad:
    def __init__(self, items=[]):   # shared list! use None
        self.items = items

# ❌ Mistake 3: Confusing class vs instance attributes
class C:
    items = []     # shared by ALL instances — mutation leaks
def __init__(self):
    ...

# ❌ Mistake 4: Name mangling — __balance is `_Class__balance`, not truly private
# It's a convention; use property/setter for real control

# ❌ Mistake 5: Not calling super().__init__() in subclass → parent state missing
class Child(Parent):
    def __init__(self, name, age):
        self.age = age        # name never set!
        # super().__init__(name) missing

# ❌ Mistake 6: Raising NotImplementedError vs defining abstract properly
```

---

## 12. More Exercises (with solutions)

### Exercise 4: Vector class with operator overloading
```python
class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)
    def __repr__(self):
        return f"Vector({self.x}, {self.y})"

v = Vector(1, 2) + Vector(3, 4)
print(v)  # Vector(4, 6)
```

### Exercise 5: Abstract Payment interface
```python
from abc import ABC, abstractmethod
class Payment(ABC):
    @abstractmethod
    def pay(self, amount):
        pass

class CreditCard(Payment):
    def pay(self, amount):
        return f"Paid {amount} via card"

class UPI(Payment):
    def pay(self, amount):
        return f"Paid {amount} via UPI"

for p in [CreditCard(), UPI()]:
    print(p.pay(100))
```

### Exercise 6: Singleton class
```python
class Config:
    _instance = None
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

a = Config(); b = Config()
print(a is b)  # True
```

### Exercise 7: Class decorator / property validation
```python
class Temperature:
    def __init__(self, celsius):
        self._celsius = celsius
    @property
    def fahrenheit(self):
        return self._celsius * 9 / 5 + 32
    @property
    def celsius(self):
        return self._celsius
    @celsius.setter
    def celsius(self, v):
        if v < -273.15:
            raise ValueError("Below absolute zero")
        self._celsius = v
```

---

## 13. Summary

| Concept | Description | Example |
|---------|-------------|---------|
| Class | Blueprint | class Dog: |
| Object | Instance | dog = Dog() |
| Method | Function in class | def bark(self): |
| Attribute | Variable in class | self.name = name |
| Inheritance | Create from existing class | class Child(Parent): |
| Polymorphism | Same interface, different implementations | animal.speak() |
| Encapsulation | Hide internal state | self.__balance |
| Abstraction | ABC / abstractmethod | @abstractmethod |

## Practical Takeaways
- Use OOP to model real-world entities and reduce duplication via inheritance.
- Encapsulate state; expose via properties/methods for validation.
- Prefer composition + ABCs for flexible, testable designs.
- Know `__str__`/`__repr__`/`__eq__` — they make classes usable in print, sets, dicts.
- Return `self` from mutators to enable fluent/method-chaining style.

## Chapter Quiz (5 MCQ)

1. Which method initializes a new object?
   a) `__init__`  b) `__new__`  c) `__main__`  d) `__call__`
   **Answer: a**

2. `class Cat(Animal):` demonstrates:
   a) encapsulation  b) inheritance  c) polymorphism  d) abstraction
   **Answer: b**

3. Name mangling changes `__balance` to:
   a) `_balance`  b) `_Class__balance`  c) `__Class__balance`  d) `balance`
   **Answer: b**

4. `@abstractmethod` requires the class to inherit from:
   a) `object`  b) `ABC`  c) `Base`  d) `Interface`
   **Answer: b**

5. Returning `self` from methods enables:
   a) recursion  b) method chaining  c) inheritance  d) serialization
   **Answer: b**

## Next: Exceptions
We'll cover exception handling, try/except, and custom exceptions.
