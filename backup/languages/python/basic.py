"""
languages/python/basic.py — Python Starter
Run:  python languages/python/basic.py

The first file to run in your placement journey. Every section is a
printable, runnable mini-lesson. Read it top to bottom, run it, then
rewrite each section from memory before moving to numpy-pandas.py.
"""

# === 1. Comments, variables & types ===
name = "Raushan"          # str
age = 26                  # int
height = 5.9              # float
is_learning = True        # bool
nothing = None            # NoneType (PHP: null)

print("=== 1. Types ===")
print(f"{name=}  {age=}  {height=}  {is_learning=}  {nothing=}")
print(f"types -> {type(name).__name__}, {type(age).__name__}, "
      f"{type(height).__name__}, {type(is_learning).__name__}")

# === 2. Collections ===
topics = ["Python", "DSA", "ML", "RAG", "Agents"]        # list (ordered, mutable)
coords = (1, 2, 3)                                        # tuple (immutable)
skills = {"python", "sql", "docker"}                      # set (unique, O(1) in)
profile = {"name": name, "city": "Patna", "age": age}     # dict (PHP assoc array)

print("\n=== 2. Collections ===")
print(f"list  -> {topics}")
print(f"tuple -> {coords}")
print(f"set   -> {skills}")
print(f"dict  -> {profile}")
print(f"get age -> {profile.get('age')}   (safe: no crash if key missing)")

# === 3. Control flow (PHP -> Python) ===
# && -> and, || -> or, ! -> not ; braces -> indentation
if age >= 25 and name == "Raushan":
    print("\n=== 3. Control flow ===")
    print("25+ and Raushan -> condition true")

for i, topic in enumerate(topics, 1):      # PHP: foreach
    if i == 2:
        continue
    print(f"  topic #{i}: {topic}")

n = 5
while n > 0:
    n -= 1
print("countdown done")

# === 4. Functions ===
def average(numbers):
    """Return mean of a list; 0 for empty (avoid ZeroDivisionError)."""
    return sum(numbers) / len(numbers) if numbers else 0

def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

def total(*args):                # *args -> accepts any number of args
    return sum(args)

def describe(**kwargs):          # **kwargs -> accepts named args as dict
    return ", ".join(f"{k}={v}" for k, v in kwargs.items())

print("\n=== 4. Functions ===")
print(f"average -> {average([10, 20, 30, 40])}   (empty: {average([])})")
print(greet("Raushan"))
print(f"total   -> {total(1, 2, 3, 4, 5)}")
print(f"describe-> {describe(city='Patna', role='AI Engineer')}")

# === 5. Classes (OOP) ===
class Student:
    def __init__(self, name):
        self.name = name
        self.topics = []

    def add_topic(self, topic):
        self.topics.append(topic)

    def study(self):
        print(f"  {self.name} is studying: {', '.join(self.topics)}")

student = Student("Raushan")
student.add_topic("RAG")
student.add_topic("Agents")
print("\n=== 5. Classes ===")
student.study()

# === 6. List comprehensions (PHP array_map, but shorter) ===
prices = [200, 450, 300]
discounted = [p * 0.9 for p in prices]          # 10% off each
squares = [x * x for x in range(6)]
evens = [x for x in range(10) if x % 2 == 0]

print("\n=== 6. Comprehensions ===")
print(f"prices    -> {prices}")
print(f"10% off   -> {discounted}")
print(f"squares   -> {squares}")
print(f"evens     -> {evens}")

# === 7. String methods & f-strings ===
text = "  Hello, AI Engineering!  "
print("\n=== 7. Strings ===")
print(f"strip   -> '{text.strip()}'")
print(f"lower   -> {text.strip().lower()}")
print(f"split   -> {text.strip().split()}")
print(f"join    -> {'--'.join(['A', 'B', 'C'])}")
print(f"replace -> {text.strip().replace('AI', 'Agentic AI')}")
print(f"multiline:\n"
      f"  name: {name}\n"
      f"  age:  {age:03d}\n"
      f"  height: {height:.2f}")

# === 8. Error handling ===
print("\n=== 8. Errors ===")
def divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "cannot divide by zero"
    finally:
        pass

print(f"10/2 = {divide(10, 2)}")
print(f"10/0 = {divide(10, 0)}")

# === 9. Reading input (interview practice) ===
def is_palindrome(word: str) -> bool:
    w = word.lower().replace(" ", "")
    return w == w[::-1]

print("\n=== 9. Quick checks ===")
for w in ["racecar", "hello", "A man a plan a canal Panama"]:
    print(f"  palindrome({w!r}) = {is_palindrome(w)}")

# === 10. The classic: matrix multiply WITHOUT numpy ===
def matrix_multiply(A, B):
    rows_a, cols_a = len(A), len(A[0])
    rows_b, cols_b = len(B), len(B[0])
    if cols_a != rows_b:
        raise ValueError("A cols must equal B rows")
    C = [[0] * cols_b for _ in range(rows_a)]
    for i in range(rows_a):
        for j in range(cols_b):
            for k in range(cols_a):
                C[i][j] += A[i][k] * B[k][j]
    return C

print("\n=== 10. Matrix multiply ===")
A = [[1, 2], [3, 4]]
B = [[5, 6], [7, 8]]
print(f"A x B = {matrix_multiply(A, B)}   (expect [[19, 22], [43, 50]])")

print("\nBasic.py complete. Next: languages/python/numpy-pandas.py")