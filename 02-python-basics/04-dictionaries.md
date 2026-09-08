# Python Dictionaries

---

## Learning Objectives
- Understand what dictionaries are
- Master dictionary operations and methods
- Learn dictionary comprehensions
- Practice with real examples

---

## 1. What is a Dictionary?

A dictionary is an unordered collection of key-value pairs.

```python
# Creating dictionaries
person = {
    "name": "Raushan",
    "age": 25,
    "city": "Delhi"
}

# Empty dict
empty = {}

# Using dict()
person = dict(name="Raushan", age=25)
```

---

## 2. Dictionary Access

```python
person = {
    "name": "Raushan",
    "age": 25,
    "city": "Delhi"
}

# Access values
print(person["name"])    # Raushan
print(person.get("age"))  # 25

# Access with default
print(person.get("phone", "N/A"))  # N/A

# Access all keys/values
print(person.keys())     # dict_keys(['name', 'age', 'city'])
print(person.values())   # dict_values(['Raushan', 25, 'Delhi'])
print(person.items())    # dict_items([('name', 'Raushan'), ('age', 25), ('city', 'Delhi')])
```

---

## 3. Dictionary Modification

```python
person = {"name": "Raushan", "age": 25}

# Add/Update
person["city"] = "Delhi"     # Add
person["age"] = 26           # Update
print(person)  # {'name': 'Raushan', 'age': 26, 'city': 'Delhi'}

# Update multiple
person.update({"phone": "123", "email": "raushan@example.com"})
print(person)

# Remove
del person["phone"]          # Remove by key
print(person)

# pop() - Remove and return
age = person.pop("age")
print(age)      # 26
print(person)   # {'name': 'Raushan', 'city': 'Delhi'}

# popitem() - Remove last item
last = person.popitem()
print(last)     # ('city', 'Delhi')

# clear() - Remove all
person.clear()
print(person)   # {}
```

---

## 4. Dictionary Operations

### Membership Test
```python
person = {"name": "Raushan", "age": 25}

print("name" in person)    # True
print("phone" in person)   # False
print("Raushan" in person.values())  # True
```

### Merge Dictionaries
```python
dict1 = {"a": 1, "b": 2}
dict2 = {"c": 3, "d": 4}

# Using ** (Python 3.5+)
merged = {**dict1, **dict2}
print(merged)  # {'a': 1, 'b': 2, 'c': 3, 'd': 4}

# Using update()
dict1.update(dict2)
print(dict1)  # {'a': 1, 'b': 2, 'c': 3, 'd': 4}
```

### Length
```python
person = {"name": "Raushan", "age": 25}
print(len(person))  # 2
```

---

## 5. Dictionary Methods

### Common Methods
```python
person = {"name": "Raushan", "age": 25, "city": "Delhi"}

# get() - Get value with default
print(person.get("name"))        # Raushan
print(person.get("phone", "N/A"))  # N/A

# keys() - Get all keys
print(person.keys())  # dict_keys(['name', 'age', 'city'])

# values() - Get all values
print(person.values())  # dict_values(['Raushan', 25, 'Delhi'])

# items() - Get all key-value pairs
print(person.items())
# dict_items([('name', 'Raushan'), ('age', 25), ('city', 'Delhi')])

# copy() - Create copy
copy = person.copy()
print(copy)

# setdefault() - Get or set
person.setdefault("phone", "123")
print(person)  # {'name': 'Raushan', 'age': 25, 'city': 'Delhi', 'phone': '123'}

# update() - Update multiple
person.update({"age": 26, "city": "Mumbai"})
print(person)
```

---

## 6. Dictionary Comprehensions

### Basic Syntax
```python
# {key_expression: value_expression for item in iterable}

# Square numbers
squares = {x: x**2 for x in range(10)}
print(squares)
# {0: 0, 1: 1, 2: 4, 3: 9, 4: 16, 5: 25, 6: 36, 7: 49, 8: 64, 9: 81}

# Filter
even_squares = {x: x**2 for x in range(10) if x % 2 == 0}
print(even_squares)
# {0: 0, 2: 4, 4: 16, 6: 36, 8: 64}
```

### Real Examples
```python
# Create dictionary from lists
keys = ["name", "age", "city"]
values = ["Raushan", 25, "Delhi"]

person = {k: v for k, v in zip(keys, values)}
print(person)  # {'name': 'Raushan', 'age': 25, 'city': 'Delhi'}

# Invert dictionary
original = {"a": 1, "b": 2, "c": 3}
inverted = {v: k for k, v in original.items()}
print(inverted)  # {1: 'a', 2: 'b', 3: 'c'}

# Filter by value
scores = {"Alice": 85, "Bob": 60, "Charlie": 95}
passed = {k: v for k, v in scores.items() if v >= 70}
print(passed)  # {'Alice': 85, 'Charlie': 95}
```

---

## 7. Nested Dictionaries

```python
# Nested dictionary
students = {
    "student1": {
        "name": "Raushan",
        "age": 25,
        "marks": {"math": 90, "science": 85}
    },
    "student2": {
        "name": "John",
        "age": 23,
        "marks": {"math": 75, "science": 80}
    }
}

# Access nested values
print(students["student1"]["name"])           # Raushan
print(students["student1"]["marks"]["math"])  # 90

# Iterate nested
for student_id, data in students.items():
    print(f"\n{student_id}:")
    for key, value in data.items():
        if isinstance(value, dict):
            print(f"  {key}:")
            for subject, marks in value.items():
                print(f"    {subject}: {marks}")
        else:
            print(f"  {key}: {value}")
```

---

## 8. Real-World Examples

### Example 1: Word Counter
```python
def count_words(text):
    words = text.lower().split()
    count = {}
    for word in words:
        count[word] = count.get(word, 0) + 1
    return count

text = "hello world hello python world hello"
print(count_words(text))
# {'hello': 3, 'world': 2, 'python': 1}
```

### Example 2: Contact Book
```python
contacts = {}

def add_contact(name, phone, email=None):
    contacts[name] = {
        "phone": phone,
        "email": email,
        "favorite": False
    }

def get_contact(name):
    return contacts.get(name, "Contact not found")

def toggle_favorite(name):
    if name in contacts:
        contacts[name]["favorite"] = not contacts[name]["favorite"]

add_contact("Raushan", "1234567890", "raushan@example.com")
add_contact("John", "0987654321")
toggle_favorite("Raushan")
print(contacts)
```

### Example 3: Group By Category
```python
def group_by_category(items, key):
    groups = {}
    for item in items:
        category = item[key]
        if category not in groups:
            groups[category] = []
        groups[category].append(item)
    return groups

students = [
    {"name": "Raushan", "grade": "A"},
    {"name": "John", "grade": "B"},
    {"name": "Sarah", "grade": "A"}
]

grouped = group_by_category(students, "grade")
print(grouped)
# {'A': [{'name': 'Raushan', 'grade': 'A'}, {'name': 'Sarah', 'grade': 'A'}],
#  'B': [{'name': 'John', 'grade': 'B'}]}
```

---

## 9. Exercises

### Exercise 1: Merge Two Dictionaries
```python
# Merge two dictionaries, handle duplicate keys
dict1 = {"a": 1, "b": 2}
dict2 = {"b": 3, "c": 4}

# Write your code here
```

### Exercise 2: Invert Dictionary
```python
# Swap keys and values
original = {"a": 1, "b": 2, "c": 3}

# Write your code here
```

### Exercise 3: Find Common Keys
```python
# Find keys present in both dictionaries
dict1 = {"a": 1, "b": 2, "c": 3}
dict2 = {"b": 4, "c": 5, "d": 6}

# Write your code here
```

### Exercise 4: Nested Dictionary Access
```python
# Access nested values safely
data = {"user": {"profile": {"name": "Raushan"}}}

# Write your code here
```

---

## 10. Interview Questions

### Q1: What is the difference between get() and []?
**Answer:**
- `get()` returns default value if key not found
- `[]` raises KeyError

```python
d = {"a": 1}
print(d.get("b", 0))  # 0
# print(d["b"])       # ❌ KeyError
```

### Q2: Are dictionaries ordered?
**Answer:**
- Python 3.7+: Dictionaries maintain insertion order
- Earlier versions: Unordered

```python
d = {"b": 2, "a": 1, "c": 3}
print(list(d.keys()))  # ['b', 'a', 'c'] (Python 3.7+)
```

### Q3: What can be dictionary keys?
**Answer:**
- Any immutable type: strings, numbers, tuples
- Cannot use lists or other dictionaries

```python
# Valid
d = {"name": "Raushan", 1: "one", (1,2): "tuple"}

# Invalid
# d = {[1,2]: "list"}  # ❌ TypeError
```

### Q4: What is the time complexity of dictionary operations?
**Answer:**
- Access: O(1) average
- Insert: O(1) average
- Delete: O(1) average
- Search: O(1) average

Dictionaries use hash tables for O(1) average lookup.

### Q5: How to count frequency of elements?
**Answer:**
```python
from collections import Counter

# Method 1: Manual
def count_freq(lst):
    freq = {}
    for item in lst:
        freq[item] = freq.get(item, 0) + 1
    return freq

# Method 2: Counter
lst = [1, 2, 2, 3, 3, 3]
print(Counter(lst))  # Counter({3: 3, 2: 2, 1: 1})
```

---

## 11. Summary

| Method | Description | Example |
|--------|-------------|---------|
| get(k, d) | Get value or default | d.get("a", 0) |
| keys() | Get all keys | d.keys() |
| values() | Get all values | d.values() |
| items() | Get key-value pairs | d.items() |
| update(d) | Update multiple | d.update({"a": 1}) |
| pop(k) | Remove and return | d.pop("a") |
| copy() | Create copy | d.copy() |
| setdefault(k, v) | Get or set | d.setdefault("a", 0) |

---

## Next: Control Flow
We'll cover if/elif/else, loops, and comprehensions.
