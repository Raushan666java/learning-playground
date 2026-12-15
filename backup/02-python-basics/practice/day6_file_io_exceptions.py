"""
Day 6: File I/O and Exceptions - open, read/write, try/except, pathlib, json, pickle
Scientific Method: Observe -> Hypothesize -> Experiment -> Analyze -> Conclude
"""

print("=" * 60)
print("SPACED RECALL WARM-UP (answer before pressing Enter!)")
print("=" * 60)

from spaced_recall import recall_group

recall_group(
    "Functions & Modules",
    [
        ("What does return do in a function?", "Sends a value back to the caller and stops the function"),
        ("Which keyword imports a module?", "import (e.g. import json)"),
        ("What is a list comprehension? Give the pattern.", "[expr for item in iterable] - e.g. [x*2 for x in range(5)]"),
        ("What error does int('abc') raise?", "ValueError"),
    ],
)

print("=" * 60)
print("EXPERIMENT 1: Write a file")
print("=" * 60)

# Mode 'w' creates or truncates the file
with open("sample_data.txt", "w", encoding="utf-8") as f:
    f.write("Line 1: hello\n")
    f.write("Line 2: world\n")
    f.write("Line 3: python\n")

print("Created sample_data.txt with 3 lines")
print()

# QUESTION: What happens if we open in 'w' again?
with open("sample_data.txt", "w", encoding="utf-8") as f:
    f.write("OVERWRITTEN\n")

with open("sample_data.txt", "r", encoding="utf-8") as f:
    print(f"After 'w' rewrite: '{f.read().strip()}'")
print()

print("=" * 60)
print("EXPERIMENT 2: Append mode 'a'")
print("=" * 60)

# Mode 'a' adds to the end without deleting
with open("sample_data.txt", "a", encoding="utf-8") as f:
    f.write("Appended line\n")
    f.write("Another appended line\n")

with open("sample_data.txt", "r", encoding="utf-8") as f:
    print("Full content:")
    print(f.read())
print()

print("=" * 60)
print("EXPERIMENT 3: Read methods")
print("=" * 60)

with open("sample_data.txt", "w", encoding="utf-8") as f:
    f.write("apple\nbanana\ncherry\n")

# read() - whole file as string
with open("sample_data.txt", "r", encoding="utf-8") as f:
    content = f.read()
    print(f"read(): {content!r}")

# readline() - one line at a time
with open("sample_data.txt", "r", encoding="utf-8") as f:
    first = f.readline()
    second = f.readline()
    print(f"readline() x2: {first!r} | {second!r}")

# readlines() - list of lines
with open("sample_data.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()
    print(f"readlines(): {lines}")

# iterate directly
with open("sample_data.txt", "r", encoding="utf-8") as f:
    stripped = [line.strip() for line in f]
    print(f"Iterated + strip(): {stripped}")
print()

print("=" * 60)
print("EXPERIMENT 4: try/except")
print("=" * 60)

# QUESTION: What happens when something fails?
try:
    result = 10 / 0
except ZeroDivisionError as e:
    print(f"Caught ZeroDivisionError: {e}")
print()

# Multiple exception types
try:
    value = int("abc")
except ValueError as e:
    print(f"Caught ValueError: {e}")
print()

print("=" * 60)
print("EXPERIMENT 5: try/except/else/finally")
print("=" * 60)

def divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError as e:
        print(f"Error: {e}")
        return None
    else:
        print(f"No error. Result: {result}")  # Runs only if no exception
        return result
    finally:
        print("finally always runs")  # Cleanup

divide(10, 2)
print()
divide(10, 0)
print()

print("=" * 60)
print("EXPERIMENT 6: Handling file errors")
print("=" * 60)

# QUESTION: What if file doesn't exist?
try:
    with open("does_not_exist.txt", "r", encoding="utf-8") as f:
        content = f.read()
except FileNotFoundError as e:
    print(f"Caught FileNotFoundError: {e}")
print()

print("=" * 60)
print("EXPERIMENT 7: Raise custom exceptions")
print("=" * 60)

class InsufficientFundsError(Exception):
    pass

def withdraw(balance, amount):
    if amount > balance:
        raise InsufficientFundsError(f"Cannot withdraw {amount}, balance is {balance}")
    return balance - amount

try:
    withdraw(100, 500)
except InsufficientFundsError as e:
    print(f"Custom exception caught: {e}")
print()

print("=" * 60)
print("EXPERIMENT 8: JSON file I/O (critical for APIs/AI)")
print("=" * 60)

import json

data = {
    "name": "Raushan",
    "skills": ["Python", "ML", "Docker"],
    "target_salary": 45000
}

# Save dict as JSON file
with open("profile.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2)

# Read JSON back
with open("profile.json", "r", encoding="utf-8") as f:
    loaded = json.load(f)

print(f"Loaded name: {loaded['name']}")
print(f"Loaded skills: {loaded['skills']}")
print(f"Round-trip preserved: {loaded == data}")

# Pretty print
with open("profile.json", "r", encoding="utf-8") as f:
    print("\nFile contents:")
    print(f.read())
print()

print("=" * 60)
print("EXPERIMENT 9: pathlib (modern file paths)")
print("=" * 60)

from pathlib import Path

# Create a Path object
p = Path("sample_data.txt")
print(f"Path: {p}")
print(f"exists(): {p.exists()}")
print(f"name: {p.name}")
print(f"suffix: {p.suffix}")
print(f"parent: {p.parent}")
print(f"stat().st_size: {p.stat().st_size} bytes")

# Read/write with pathlib
p.write_text("pathlib wrote this\n")
back = p.read_text()
print(f"read_text(): {back!r}")

# Create directories
Path("my_folder").mkdir(exist_ok=True)
Path("my_folder/nested").mkdir(exist_ok=True)
print("Created my_folder/nested/")

# glob - find files
py_files = list(Path(".").glob("*.py"))
print(f".py files found: {len(py_files)} (first few): {[f.name for f in py_files[:3]]}")
print()

print("=" * 60)
print("EXPERIMENT 10: Binary files and pickle")
print("=" * 60)

import pickle

# Python objects -> binary file
model_info = {
    "name": "linear_regression",
    "weights": [0.5, -1.2, 3.3],
    "bias": 0.25,
    "trained_at": "2026-08-27"
}

with open("model.pkl", "wb") as f:
    pickle.dump(model_info, f)

# Read back
with open("model.pkl", "rb") as f:
    loaded_model = pickle.load(f)

print(f"Pickle round-trip: {loaded_model}")
print()

print("=" * 60)
print("SUMMARY: File I/O & Exceptions Rules")
print("=" * 60)
print("""
1. File modes:
   r = read, w = write (truncates), a = append, r+ = read/write
   b = binary (wb, rb), + = update (r+)

2. Always use 'with' (context manager) - auto-closes file
   with open(file, mode) as f:

3. Read methods: read(), readline(), readlines(), iterate directly

4. try/except/else/finally:
   try      -> risky code
   except   -> handles errors
   else     -> runs if NO error
   finally  -> ALWAYS runs (cleanup)

5. Custom exceptions: class MyError(Exception): pass

6. JSON files: json.dump(data, f) out, json.load(f) in
   - This is how APIs and AI services exchange data!

7. pathlib: Path('file').read_text() / write_text() / exists()
   - Modern way to handle file paths

8. pickle: Python object -> binary for ML model persistence
   joblib is used more often for sklearn models
""")