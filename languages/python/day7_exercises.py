"""
Day 7 Exercises: OOP in Python
Scientific Method: Predict -> Run -> Analyze
"""

print("=" * 60)
print("EXERCISE 1: Bank account class")
print("=" * 60)

# TODO: Create a BankAccount class with:
# - __init__(owner, balance)
# - deposit(amount)
# - withdraw(amount) - reject if insufficient funds (print message)
# - get_balance()

class BankAccount:
    # Your code here:
    pass

# Test:
try:
    acc = BankAccount("Raushan", 1000)
    acc.deposit(500)
    acc.withdraw(200)
    print(f"Final balance: {acc.get_balance()}")  # Expected: 1300
    acc.withdraw(99999)  # Should print an error message
except (AttributeError, TypeError):
    print("  (awaiting your BankAccount implementation)")
print()

print("=" * 60)
print("EXERCISE 2: Rectangle area with property")
print("=" * 60)

# TODO: Rectangle class with width and height.
# - @property area (computed, not stored)
# - @property perimeter
# - __str__ returns "Rectangle(width=5, height=3)"

class Rectangle:
    # Your code here:
    pass

try:
    r = Rectangle(5, 3)
    print(f"Area: {r.area}")        # 15
    print(f"Perimeter: {r.perimeter}")  # 16
    print(f"String: {r}")           # Rectangle(width=5, height=3)
except (AttributeError, TypeError):
    print("  (awaiting your Rectangle implementation)")
print()

print("=" * 60)
print("EXERCISE 3: Inheritance - shape hierarchy")
print("=" * 60)

# TODO: Create Shape (base, abstract area() method) -> Circle, Square
# Circle: __init__(radius), area = pi * r^2
# Square: __init__(side), area = side^2

import math
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Circle(Shape):
    # Your code here:
    pass

class Square(Shape):
    # Your code here:
    pass

try:
    shapes = [Circle(2), Square(3)]
    for shape in shapes:
        print(f"{shape.__class__.__name__}: area = {shape.area()}")

    print("(Expected: Circle: 12.57, Square: 9)")
except (AttributeError, TypeError):
    print("  (awaiting your Circle/Square implementation)")
print()

print("=" * 60)
print("EXERCISE 4: super() - job hierarchy")
print("=" * 60)

# TODO: Person -> Employee(F) -> Manager
# Person: name, age
# Employee: + salary (calls super().__init__)
# Manager: + team_size (calls super().__init__)
# Each with a describe() method that includes the parent info.

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def describe(self):
        return f"{self.name}, age {self.age}"

class Employee(Person):
    # Your code here:
    # def __init__(self, name, age, salary):
    #     super().__init__(name, age)
    #     ...
    pass

class Manager(Employee):
    # Your code here:
    pass

try:
    m = Manager("Raushan", 25, 45000, 4)
    print(m.describe())
    print("(Expected: Raushan, age 25, salary 45000, manages 4)")
except (AttributeError, TypeError):
    print("  (awaiting your Person/Employee/Manager implementation)")
print()

print("=" * 60)
print("EXERCISE 5: Dunder methods - Temperature class")
print("=" * 60)

# TODO: Temperature class storing Celsius.
# - __init__(celsius)
# - __str__: "25.0C"
# - __eq__: compare to another Temperature OR a number (same as celsius)
# - __lt__: less-than comparison
# - convert to Fahrenheit as method

class Temperature:
    # Your code here:
    pass

try:
    t1 = Temperature(25)
    t2 = Temperature(30)
    print(f"t1: {t1}")                    # 25.0C
    print(f"t1 == Temperature(25): {t1 == Temperature(25)}")  # True
    print(f"t1 < t2: {t1 < t2}")          # True
except (AttributeError, TypeError):
    print("  (awaiting your Temperature implementation)")
print()

print("=" * 60)
print("EXERCISE 6: Classmethod alternative constructor")
print("=" * 60)

# TODO: User class with username + email.
# Add a classmethod from_email that creates a User where
# username comes from the part before @ in email.
# Example: from_email("raushan@example.com") -> username="raushan"

class User:
    # Your code here:
    pass

try:
    u = User.from_email("raushan@example.com")
    print(f"Username: {u.username}")   # raushan
    print(f"Email: {u.email}")         # raushan@example.com
except (AttributeError, TypeError):
    print("  (awaiting your User classmethod implementation)")
print()

print("=" * 60)
print("EXERCISE 7: Dataclass - Book")
print("=" * 60)

# TODO: @dataclass Book with title, author, pages.
# - methods: reading_time() = pages / 40 minutes (hour estimate)
# - print repr

from dataclasses import dataclass

# Your code here:
@dataclass
class Book:
    # ...
    pass

try:
    book = Book("AI Engineering", "Rohit", 400)
    print(f"Book: {book}")
    print(f"Reading time (hours): {book.reading_time()}")  # 10.0
except (AttributeError, TypeError):
    print("  (awaiting your Book dataclass implementation)")
print()

print("=" * 60)
print("EXERCISE 8: Polymorphism - animal sounds")
print("=" * 60)

# TODO: Duck-style polymorphism. Write a function animal_sound(animal)
# that works for any object with a sound() method.
# Create Dog, Cat, Cow classes each with sound().

class Dog:
    def sound(self):
        return "Woof"

class Cat:
    def sound(self):
        return "Meow"

class Cow:
    def sound(self):
        return "Moo"

# Your code here:
def animal_sound(animal):
    # Return animal.sound()
    pass

print(animal_sound(Dog()))
print(animal_sound(Cat()))
print(animal_sound(Cow()))  # Note: animal_sound with pass returns None for now
print()

print("=" * 60)
print("EXERCISE 9: __len__ and __getitem__ (interview classic)")
print("=" * 60)

# TODO: SimpleStack class that behaves like a collection.
# - push(item), pop()
# - __len__: number of items
# - __getitem__(index): access by index like stack[0]
# - __iter__: allow for item in stack

class SimpleStack:
    # Your code here:
    pass

try:
    stack = SimpleStack()
    stack.push("a")
    stack.push("b")
    stack.push("c")
    print(f"len(stack): {len(stack)}")        # 3
    print(f"stack[0]: {stack[0]}")            # a
    print(f"pop: {stack.pop()}")              # c
    print(f"Multiple: {[x for x in stack]}")  # ['a', 'b']
except (AttributeError, TypeError):
    print("  (awaiting your SimpleStack implementation)")
print()

print("=" * 60)
print("EXERCISE 10: Mini RAG Document class (AI project)")
print("=" * 60)

# TODO: Build a Document class and Corpus class - a mini RAG foundation.
# Document: id, text, metadata dict
#   - word_count()
#   - snippet(limit=50) -> first N chars + "..." if longer
# Corpus: holds list of Documents
#   - add(doc)
#   - search(keyword) -> list of docs whose text contains keyword (case-insensitive)

class Document:
    # Your code here:
    pass

class Corpus:
    # Your code here:
    pass

# Test:
try:
    corpus = Corpus()
    corpus.add(Document(1, "Python is a great language for machine learning.", {"source": "book"}))
    corpus.add(Document(2, "FastAPI helps build AI backends quickly.", {"source": "blog"}))
    corpus.add(Document(3, "Machine learning models need clean data.", {"source": "docs"}))

    print("Docs with 'machine':")
    for doc in corpus.search("machine"):
        print(f"  #{doc.id}: {doc.snippet(30)}")
except (AttributeError, TypeError):
    print("  (awaiting your Document/Corpus implementation)")

print()
print("=" * 60)
print("COMPLETE! Run your code and check outputs.")
print("=" * 60)