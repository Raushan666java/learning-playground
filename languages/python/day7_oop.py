"""
Day 7: OOP in Python - classes, __init__, inheritance, polymorphism, dunder methods, dataclasses
Scientific Method: Observe -> Hypothesize -> Experiment -> Analyze -> Conclude
"""

print("=" * 60)
print("SPACED RECALL WARM-UP (answer before pressing Enter!)")
print("=" * 60)

from spaced_recall import recall_group

recall_group(
    "File I/O & Exceptions",
    [
        ("What does 'w' mode do to an existing file?", "Truncates it - deletes ALL existing content"),
        ("What does 'a' mode do?", "Appends to the end without deleting"),
        ("Which keyword opens a file safely?", "with (auto-closes the file)"),
        ("Order of try/except/else/finally?", "try risky code, except on error, else on success, finally always"),
    ],
)

print("=" * 60)
print("EXPERIMENT 1: Basic class")
print("=" * 60)

class Student:
    # Class attribute (shared by all instances)
    university = "AI University"

    def __init__(self, name, grade):
        # Instance attributes (unique per instance)
        self.name = name
        self.grade = grade

    def introduce(self):
        return f"Hi, I'm {self.name}. My grade is {self.grade}."

# Create instances
s1 = Student("Raushan", "A")
s2 = Student("Alice", "B+")

print(s1.introduce())
print(f"s1.university: {s1.university}")
print(f"Student.university: {Student.university}")

# QUESTION: What if we change class attribute?
Student.university = "New AI University"
print(f"s1 sees: {s1.university} (class attr change affects all)")
print()

print("=" * 60)
print("EXPERIMENT 2: Instance vs Class attributes")
print("=" * 60)

class Counter:
    count = 0  # Class attribute

    def __init__(self):
        Counter.count += 1
        self.instance_id = Counter.count

c1 = Counter()
c2 = Counter()
c3 = Counter()
print(f"class count: {Counter.count}")
print(f"c1 instance_id: {c1.instance_id}")
print(f"c3 instance_id: {c3.instance_id}")
print()

print("=" * 60)
print("EXPERIMENT 3: Inheritance")
print("=" * 60)

class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        raise NotImplementedError("Subclasses must implement this")

class Dog(Animal):
    def speak(self):
        return f"{self.name} says Woof"

class Cat(Animal):
    def speak(self):
        return f"{self.name} says Meow"

animals = [Dog("Buddy"), Cat("Kitty")]
for animal in animals:
    print(animal.speak())  # Polymorphism: same call, different behavior
print()

print("=" * 60)
print("EXPERIMENT 4: super() and method override")
print("=" * 60)

class Vehicle:
    def __init__(self, brand, wheels):
        self.brand = brand
        self.wheels = wheels

    def info(self):
        return f"{self.brand} with {self.wheels} wheels"

class Car(Vehicle):
    def __init__(self, brand, wheels, seats):
        super().__init__(brand, wheels)  # Call parent constructor
        self.seats = seats

    def info(self):  # Override parent method
        base = super().info()  # Call parent version too
        return f"{base} and {self.seats} seats"

car = Car("Tesla", 4, 5)
print(car.info())
print()

print("=" * 60)
print("EXPERIMENT 5: Encapsulation with @property")
print("=" * 60)

class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self._balance = balance  # 'protected' by convention

    @property
    def balance(self):  # Getter - read-only access
        return self._balance

    @balance.setter
    def balance(self, amount):  # Setter - validation
        if amount < 0:
            raise ValueError("Balance can't be negative")
        self._balance = amount

    def deposit(self, amount):
        self._balance += amount
        return self._balance

account = BankAccount("Raushan", 1000)
print(f"Balance via property: {account.balance}")
account.deposit(500)
print(f"After deposit: {account.balance}")
account.balance = 200  # Uses setter (validated)
print(f"After setter: {account.balance}")
# account.balance = -50  # Would raise ValueError
print()

print("=" * 60)
print("EXPERIMENT 6: Dunder methods __str__, __repr__, __eq__")
print("=" * 60)

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):  # Human-readable (print)
        return f"Point({self.x}, {self.y})"

    def __repr__(self):  # Developer-readable (debug)
        return f"Point(x={self.x!r}, y={self.y!r})"

    def __eq__(self, other):  # Equality comparison
        return isinstance(other, Point) and self.x == other.x and self.y == other.y

    def __add__(self, other):  # + operator overload
        return Point(self.x + other.x, self.y + other.y)

p1 = Point(1, 2)
p2 = Point(1, 2)
p3 = Point(3, 4)

print(f"__str__: {p1}")              # Point(1, 2)
print(f"__repr__: {p1!r}")           # Point(x=1, y=2)
print(f"p1 == p2: {p1 == p2}")       # True (using __eq__)
print(f"p1 + p3: {p1 + p3}")         # Point(4, 6) (using __add__)
print()

print("=" * 60)
print("EXPERIMENT 7: @classmethod and @staticmethod")
print("=" * 60)

class Employee:
    raise_pct = 1.05

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    @classmethod
    def from_string(cls, data):  # cls = the class itself
        name, salary = data.split(",")
        return cls(name.strip(), float(salary))

    @classmethod
    def set_raise_pct(cls, value):  # Modifies class attr via cls
        cls.raise_pct = value

    @staticmethod
    def is_valid_name(name):  # No self/cls - pure utility
        return len(name) > 2

    def get_annual(self):
        return self.salary * 12 * Employee.raise_pct

# Use classmethod as alternative constructor
emp = Employee.from_string("Raushan, 45000")
print(f"Name: {emp.name}, Salary: {emp.salary}")

# Use staticmethod
print(f"is_valid_name('Raushan'): {Employee.is_valid_name('Raushan')}")
print(f"is_valid_name('Ab'): {Employee.is_valid_name('Ab')}")
print(f"Annual with raise: {emp.get_annual()}")
print()

print("=" * 60)
print("EXPERIMENT 8: Dataclasses")
print("=" * 60)

from dataclasses import dataclass

@dataclass
class Product:
    name: str
    price: float
    quantity: int = 0

    def total_value(self):
        return self.price * self.quantity

p = Product("Laptop", 1200.0, 3)
print(f"Auto __str__ from dataclass: {p}")
print(f"Total value: {p.total_value()}")
print()

# Dataclass gives __init__, __repr__, __eq__ for free!
p1 = Product("Mouse", 25.0, 5)
p2 = Product("Mouse", 25.0, 5)
print(f"p1 == p2 (auto eq): {p1 == p2}")
print()

print("=" * 60)
print("EXPERIMENT 9: MRO - Method Resolution Order")
print("=" * 60)

class A:
    def greet(self):
        return "Hello from A"

class B(A):
    def greet(self):
        return "Hello from B"

class C(A):
    def greet(self):
        return "Hello from C"

class D(B, C):  # Multiple inheritance
    pass

d = D()
print(f"d.greet(): {d.greet()}")
print(f"MRO: {[cls.__name__ for cls in D.__mro__]}")
print()

print("=" * 60)
print("EXPERIMENT 10: Abstract base class (ABC)")
print("=" * 60)

from abc import ABC, abstractmethod

class Model(ABC):  # Abstract class - can't be instantiated
    @abstractmethod
    def train(self, X, y):
        pass

    @abstractmethod
    def predict(self, X):
        pass

    def base_description(self):  # Concrete method
        return "This is an ML model"

class LinearModel(Model):
    def train(self, X, y):
        return "Training linear model..."

    def predict(self, X):
        return [0.5] * len(X)

model = LinearModel()
print(model.train([1, 2], [2, 4]))
print(f"Predictions: {model.predict([1, 2, 3])}")
print(f"Concrete method: {model.base_description()}")
# Model() would raise: Can't instantiate abstract class
print()

print("=" * 60)
print("SUMMARY: OOP Rules")
print("=" * 60)
print("""
1. Class = blueprint, Object = instance
   - __init__ = constructor, self = the instance
   - Class attr (shared) vs Instance attr (unique)

2. Inheritance: Child(Parent), super() calls parent
   - Override methods to change behavior

3. Polymorphism: same method name, different behavior
   - Duck typing: "if it quacks, it's a duck"

4. Encapsulation: _private by convention, @property for getter/setter

5. Dunder methods: __str__, __repr__, __eq__, __add__, __len__, __iter__

6. @classmethod: uses cls, alternative constructors
   @staticmethod: no self/cls, utility functions

7. @dataclass: auto __init__, __repr__, __eq__

8. ABC: abstract classes with @abstractmethod - define contracts
   - Very common in AI: Model base class, Agent base class

Interview Tip: AI frameworks use ABC a LOT (sklearn estimators,
LangChain BaseTool, BaseChatModel). Know MRO for multiple inheritance.
""")