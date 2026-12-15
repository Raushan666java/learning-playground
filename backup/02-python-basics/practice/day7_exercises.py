"""
Day 7 Exercises: OOP in Python (FILL-IN-THE-BLANK)
Replace every `____` with the missing code. Do NOT delete anything else.
Run:  python day7_exercises.py      (see your outputs)
Grade: python check_answers.py day7 (auto-score, instant feedback)
Peek at day7_answers.py ONLY after you attempt each one.
"""


# EXERCISE 1: Bank account with deposit / withdraw / get_balance
# TODO: fill the 4 blanks
class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance  # BLANK 1: store balance on self

    def deposit(self, amount):
        self.balance += amount  # BLANK 2: add amount to balance
        return self.balance

    def withdraw(self, amount):
        if amount > self.balance:  # BLANK 3: cannot withdraw more than balance
            return "Insufficient funds"
        self.balance -= amount
        return self.balance

    def get_balance(self):
        return self.balance  # BLANK 4: return the balance


# EXERCISE 2: Rectangle with computed properties + __str__
# TODO: fill the 3 blanks
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    @property
    def area(self):
        return self.width * self.height  # BLANK 1: area formula

    @property
    def perimeter(self):
        return 2 * (self.width + self.height)  # BLANK 2: perimeter formula

    def __str__(self):
        return f"Rectangle(width={self.width}, height={self.height})"  # BLANK 3


# EXERCISE 3: super() inheritance Person -> Employee -> Manager
# TODO: fill the 4 blanks
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def describe(self):
        return f"{self.name}, age {self.age}"


class Employee(Person):
    def __init__(self, name, age, salary):
        super().__init__(name, age)  # BLANK 1 + 2: call the parent constructor
        self.salary = salary

    def describe(self):
        return super().describe() + f", salary {self.salary}"


class Manager(Employee):
    def __init__(self, name, age, salary, team_size):
        super().__init__(name, age, salary)  # BLANK 3: call Employee constructor
        self.team_size = team_size

    def describe(self):
        return super().describe() + f", manages {self.team_size}"  # BLANK 4


# EXERCISE 4: Dunder methods - Temperature
# TODO: fill the 4 blanks
class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius  # BLANK 1: store the value

    def __str__(self):
        return f"{self.celsius}C"  # BLANK 2: f-string -> f"{value}C", e.g. "25C"

    def __eq__(self, other):
        return isinstance(other, Temperature) and self.celsius == other.celsius  # BLANK 3

    def __lt__(self, other):
        return self.celsius < other.celsius  # BLANK 4

    def to_fahrenheit(self):
        return self.celsius * 9 / 5 + 32


# EXERCISE 5: classmethod alternative constructor
# TODO: fill the 2 blanks
class User:
    def __init__(self, username, email):
        self.username = username
        self.email = email

    @classmethod  # BLANK 1: decorator that receives cls instead of self
    def from_email(cls, email):
        username = email.split("@")[0]  # BLANK 2: index of the part before @
        return cls(username, email)


# EXERCISE 6: SimpleStack collection (__len__ and __getitem__ interview classic)
# TODO: fill the 4 blanks
class SimpleStack:
    def __init__(self):
        self.items = []  # BLANK 1: an empty list

    def push(self, item):
        self.items.append(item)  # BLANK 2: add to the end of the list

    def pop(self):
        return self.items.pop()  # BLANK 3: remove and return last item

    def __len__(self):
        return len(self.items)  # BLANK 4: length of self.items

    def __getitem__(self, index):
        return self.items[index]

    def __iter__(self):
        return iter(self.items)


# ---------------------------------------------------------------------------
# DEMO (runs only when you execute the file directly - ignored by the grader)
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    print("=" * 50)
    print("AUTO-DEMO - run your exercises here to see output")
    print("=" * 50)

    acc = BankAccount("Raushan", 1000)
    print("EX1:", acc.deposit(500), acc.withdraw(200), acc.withdraw(99999))

    r = Rectangle(5, 3)
    print("EX2:", r.area, r.perimeter, str(r))

    m = Manager("Raushan", 25, 45000, 4)
    print("EX3:", m.describe())

    t1, t2 = Temperature(25), Temperature(30)
    print("EX4:", t1, "| equiv:", t1 == Temperature(25), "| less:", t1 < t2)

    u = User.from_email("raushan@example.com")
    print("EX5:", u.username, u.email)

    s = SimpleStack()
    for c in "abc":
        s.push(c)
    print("EX6:", len(s), s[0], s.pop(), [x for x in s])