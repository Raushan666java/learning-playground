# Day 7: File Handling & Modules

## What You'll Learn Today
1. Reading files
2. Writing files
3. Working with JSON
4. Importing modules
5. Creating modules
6. Practice problems

---

## 1. Reading Files

### Basic reading:
```python
# Create a file first
with open("test.txt", "w") as f:
    f.write("Hello World\n")
    f.write("Python is fun\n")

# Read the file
with open("test.txt", "r") as f:
    content = f.read()
    print(content)
```

Output:
```
Hello World
Python is fun
```

### Read line by line:
```python
with open("test.txt", "r") as f:
    line1 = f.readline()
    print(line1)  # Hello World\n

    line2 = f.readline()
    print(line2)  # Python is fun\n
```

### Read all lines into list:
```python
with open("test.txt", "r") as f:
    lines = f.readlines()
    print(lines)  # ['Hello World\n', 'Python is fun\n']
```

### Loop through file:
```python
with open("test.txt", "r") as f:
    for line in f:
        print(line.strip())  # strip() removes \n
```

Output:
```
Hello World
Python is fun
```

---

## 2. Writing Files

### Write modes:
```python
# "w" - Write (overwrites file)
# "a" - Append (adds to end)
# "x" - Create (fails if file exists)
```

### Write to file:
```python
with open("output.txt", "w") as f:
    f.write("Hello World\n")
    f.write("Python is fun\n")
```

### Append to file:
```python
with open("output.txt", "a") as f:
    f.write("New line\n")
```

### Write multiple lines:
```python
lines = ["Line 1\n", "Line 2\n", "Line 3\n"]

with open("output.txt", "w") as f:
    f.writelines(lines)
```

---

## 3. Working with JSON

JSON is a format for storing data.

```python
import json

# Python dict to JSON
person = {
    "name": "Raushan",
    "age": 25,
    "city": "Bihar"
}

# Write JSON
with open("person.json", "w") as f:
    json.dump(person, f)

# Read JSON
with open("person.json", "r") as f:
    data = json.load(f)
    print(data)  # {'name': 'Raushan', 'age': 25, 'city': 'Bihar'}
```

### JSON to string:
```python
import json

person = {"name": "Raushan", "age": 25}

# Python to JSON string
json_string = json.dumps(person)
print(json_string)  # {"name": "Raushan", "age": 25}

# JSON string to Python
python_dict = json.loads(json_string)
print(python_dict)  # {'name': 'Raushan', 'age': 25}
```

---

## 4. Importing Modules

Modules are files with code you can use.

```python
# Import entire module
import math
print(math.pi)  # 3.141592653589793
print(math.sqrt(16))  # 4.0

# Import specific function
from math import pi, sqrt
print(pi)  # 3.141592653589793
print(sqrt(16))  # 4.0

# Import with alias
import math as m
print(m.pi)  # 3.141592653589793

# Import all (not recommended)
from math import *
```

### Common modules:
```python
import os      # Operating system
import sys     # System
import json    # JSON
import math    # Math
import random  # Random
import datetime  # Date/time
import re      # Regular expressions
```

---

## 5. Creating Modules

### Create a file called mymodule.py:
```python
# mymodule.py

def greet(name):
    return f"Hello, {name}!"

def add(a, b):
    return a + b

PI = 3.14159
```

### Use in another file:
```python
import mymodule

print(mymodule.greet("Raushan"))  # Hello, Raushan!
print(mymodule.add(5, 3))  # 8
print(mymodule.PI)  # 3.14159
```

### Create a package:
```
mypackage/
    __init__.py
    module1.py
    module2.py
```

`__init__.py` makes it a package (can be empty).

---

## 6. Practice Problems

### Problem 1: Line Counter
```python
def count_lines(filename):
    with open(filename, "r") as f:
        lines = f.readlines()
        return len(lines)

# Create test file
with open("test.txt", "w") as f:
    f.write("Line 1\nLine 2\nLine 3\n")

print(count_lines("test.txt"))  # 3
```

### Problem 2: Word Counter
```python
def count_words(filename):
    with open(filename, "r") as f:
        content = f.read()
        words = content.split()
        return len(words)

print(count_words("test.txt"))  # 6
```

### Problem 3: Copy File
```python
def copy_file(source, destination):
    with open(source, "r") as f:
        content = f.read()
    with open(destination, "w") as f:
        f.write(content)

copy_file("test.txt", "test_copy.txt")
```

### Problem 4: Find and Replace
```python
def find_replace(filename, find, replace):
    with open(filename, "r") as f:
        content = f.read()
    
    content = content.replace(find, replace)
    
    with open(filename, "w") as f:
        f.write(content)

find_replace("test.txt", "Hello", "Hi")
```

### Problem 5: Sort File Lines
```python
def sort_lines(filename):
    with open(filename, "r") as f:
        lines = f.readlines()
    
    lines.sort()
    
    with open(filename, "w") as f:
        f.writelines(lines)

# Create unsorted file
with open("unsorted.txt", "w") as f:
    f.write("Charlie\nAlice\nBob\n")

sort_lines("unsorted.txt")

with open("unsorted.txt", "r") as f:
    print(f.read())
# Alice
# Bob
# Charlie
```

### Problem 6: CSV Reader
```python
import csv

def read_csv(filename):
    with open(filename, "r") as f:
        reader = csv.reader(f)
        for row in reader:
            print(row)

# Create CSV
with open("data.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Name", "Age", "City"])
    writer.writerow(["Raushan", 25, "Bihar"])
    writer.writerow(["Priya", 23, "Delhi"])

read_csv("data.csv")
```

### Problem 7: JSON Contact Book
```python
import json

def load_contacts(filename="contacts.json"):
    try:
        with open(filename, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

def save_contacts(contacts, filename="contacts.json"):
    with open(filename, "w") as f:
        json.dump(contacts, f, indent=2)

contacts = load_contacts()
contacts["Raushan"] = {"phone": "1234567890", "email": "raushan@example.com"}
save_contacts(contacts)
```

### Problem 8: Log Parser
```python
def parse_log(filename):
    error_count = 0
    warning_count = 0
    
    with open(filename, "r") as f:
        for line in f:
            if "ERROR" in line:
                error_count += 1
            elif "WARNING" in line:
                warning_count += 1
    
    return {"errors": error_count, "warnings": warning_count}

# Create log file
with open("app.log", "w") as f:
    f.write("INFO: App started\n")
    f.write("WARNING: Low memory\n")
    f.write("ERROR: Connection failed\n")
    f.write("INFO: Retrying\n")
    f.write("ERROR: Timeout\n")

result = parse_log("app.log")
print(result)  # {'errors': 2, 'warnings': 1}
```

---

## Summary

| Concept | Syntax | Example |
|---------|--------|---------|
| Read file | `open("file", "r")` | `with open("f.txt") as f:` |
| Write file | `open("file", "w")` | `with open("f.txt", "w") as f:` |
| Append | `open("file", "a")` | `with open("f.txt", "a") as f:` |
| Read content | `f.read()` | `content = f.read()` |
| Read lines | `f.readlines()` | `lines = f.readlines()` |
| Write | `f.write()` | `f.write("text")` |
| JSON dump | `json.dump()` | `json.dump(data, f)` |
| JSON load | `json.load()` | `data = json.load(f)` |
| Import | `import module` | `import math` |
| From import | `from mod import func` | `from math import sqrt` |

---

## What You Learned Today

1. ✅ Read files with open() and "r"
2. ✅ Write files with "w", append with "a"
3. ✅ with statement handles file closing
4. ✅ JSON stores data as text
5. ✅ json.dump() writes, json.load() reads
6. ✅ Import modules with import
7. ✅ Create your own modules
8. ✅ Practice problems

---

## Week 1 Summary

### You learned:
| Day | Topic | Key Skills |
|-----|-------|------------|
| 1 | Python Basics | print, input, variables |
| 2 | Variables & Types | Type conversion, strings |
| 3 | Control Flow | if/else, for, while |
| 4 | Lists | Create, modify, slice |
| 5 | Dicts & Sets | Key-value, unique items |
| 6 | Functions | Parameters, return, lambda |
| 7 | File I/O & Modules | Read/write, JSON, import |

### You can now:
- ✅ Write basic Python programs
- ✅ Use variables and data types
- ✅ Make decisions with if/else
- ✅ Loop with for and while
- ✅ Store data in lists and dictionaries
- ✅ Create reusable functions
- ✅ Read and write files
- ✅ Use modules

---

## Tomorrow (Week 2)

**Day 8: NumPy Foundations**
- Why NumPy
- Creating arrays
- Array operations
- Indexing and slicing
- Practice problems
