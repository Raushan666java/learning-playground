"""
Day 7 SAMPLE ANSWERS - OOP in Python
DO NOT read this until you have ATTEMPTED each exercise yourself.
Peek -> re-attempt -> then run `python check_answers.py day7`.
"""


# EXERCISE 1
class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance  # store on self

    def deposit(self, amount):
        self.balance += amount
        return self.balance

    def withdraw(self, amount):
        if amount > self.balance:
            return "Insufficient funds"
        self.balance -= amount
        return self.balance

    def get_balance(self):
        return self.balance


# EXERCISE 2
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    @property
    def area(self):
        return self.width * self.height

    @property
    def perimeter(self):
        return 2 * (self.width + self.height)

    def __str__(self):
        return f"Rectangle(width={self.width}, height={self.height})"


# EXERCISE 3
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def describe(self):
        return f"{self.name}, age {self.age}"


class Employee(Person):
    def __init__(self, name, age, salary):
        super().__init__(name, age)  # parent constructor gets name + age
        self.salary = salary

    def describe(self):
        return super().describe() + f", salary {self.salary}"


class Manager(Employee):
    def __init__(self, name, age, salary, team_size):
        super().__init__(name, age, salary)
        self.team_size = team_size

    def describe(self):
        return super().describe() + f", manages {self.team_size}"


# EXERCISE 4
class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius

    def __str__(self):
        return f"{self.celsius}C"

    def __eq__(self, other):
        return isinstance(other, Temperature) and self.celsius == other.celsius

    def __lt__(self, other):
        return self.celsius < other.celsius

    def to_fahrenheit(self):
        return self.celsius * 9 / 5 + 32


# EXERCISE 5
class User:
    def __init__(self, username, email):
        self.username = username
        self.email = email

    @classmethod  # receives cls (the class), not self
    def from_email(cls, email):
        username = email.split("@")[0]  # part before the @
        return cls(username, email)


# EXERCISE 6
class SimpleStack:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        return self.items.pop()

    def __len__(self):
        return len(self.items)

    def __getitem__(self, index):
        return self.items[index]

    def __iter__(self):
        return iter(self.items)