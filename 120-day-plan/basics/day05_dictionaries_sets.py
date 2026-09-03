# Day 5: Dictionaries & Sets

## What You'll Learn Today
1. Creating dictionaries
2. Accessing values
3. Adding/modifying items
4. Removing items
5. Dictionary methods
6. Looping through dictionaries
7. Sets
8. Practice problems

---

## 1. Creating Dictionaries

Dictionaries store key-value pairs.

```python
# Empty dictionary
empty_dict = {}

# Dictionary with items
person = {
    "name": "Raushan",
    "age": 25,
    "city": "Bihar"
}

print(person)
# {'name': 'Raushan', 'age': 25, 'city': 'Bihar'}
```

### Keys can be strings, numbers, tuples:
```python
# String keys
student = {
    "name": "Raushan",
    "roll": 101
}

# Number keys
squares = {
    1: 1,
    2: 4,
    3: 9
}

print(student["name"])  # Raushan
print(squares[2])       # 4
```

---

## 2. Accessing Values

### By key:
```python
person = {"name": "Raushan", "age": 25}

print(person["name"])  # Raushan
print(person["age"])   # 25
```

### Wrong key = Error:
```python
person = {"name": "Raushan"}
print(person["age"])  # KeyError!
```

### Using get() (safer):
```python
person = {"name": "Raushan"}

print(person.get("name"))     # Raushan
print(person.get("age"))      # None (no error)
print(person.get("age", 0))   # 0 (default value)
```

---

## 3. Adding & Modifying Items

### Add new key:
```python
person = {"name": "Raushan"}

person["age"] = 25
print(person)  # {'name': 'Raushan', 'age': 25}
```

### Modify existing key:
```python
person = {"name": "Raushan", "age": 25}

person["age"] = 26
print(person)  # {'name': 'Raushan', 'age': 26}
```

### Update multiple items:
```python
person = {"name": "Raushan", "age": 25}

person.update({"age": 26, "city": "Bihar"})
print(person)  # {'name': 'Raushan', 'age': 26, 'city': 'Bihar'}
```

---

## 4. Removing Items

### del:
```python
person = {"name": "Raushan", "age": 25, "city": "Bihar"}

del person["city"]
print(person)  # {'name': 'Raushan', 'age': 25}
```

### pop(): Remove and return value
```python
person = {"name": "Raushan", "age": 25}

removed = person.pop("name")
print(removed)   # Raushan
print(person)    # {'age': 25}
```

### popitem(): Remove last item
```python
person = {"name": "Raushan", "age": 25}

removed = person.popitem()
print(removed)   # ('age', 25)
print(person)    # {'name': 'Raushan'}
```

### clear(): Remove all
```python
person = {"name": "Raushan", "age": 25}

person.clear()
print(person)  # {}
```

---

## 5. Dictionary Methods

```python
person = {"name": "Raushan", "age": 25, "city": "Bihar"}

# keys(): Get all keys
print(person.keys())  # dict_keys(['name', 'age', 'city'])

# values(): Get all values
print(person.values())  # dict_values(['Raushan', 25, 'Bihar'])

# items(): Get all key-value pairs
print(person.items())  # dict_items([('name', 'Raushan'), ('age', 25), ('city', 'Bihar')])

# Check if key exists
print("name" in person)     # True
print("email" in person)    # False

# Length
print(len(person))  # 3

# Copy
person_copy = person.copy()
```

---

## 6. Looping Through Dictionaries

### Loop through keys:
```python
person = {"name": "Raushan", "age": 25, "city": "Bihar"}

for key in person:
    print(key)
```

Output:
```
name
age
city
```

### Loop through values:
```python
for value in person.values():
    print(value)
```

Output:
```
Raushan
25
Bihar
```

### Loop through key-value pairs:
```python
for key, value in person.items():
    print(f"{key}: {value}")
```

Output:
```
name: Raushan
age: 25
city: Bihar
```

### Example: Word count
```python
sentence = "hello world hello python world hello"
words = sentence.split()

word_count = {}
for word in words:
    if word in word_count:
        word_count[word] += 1
    else:
        word_count[word] = 1

print(word_count)
# {'hello': 3, 'world': 2, 'python': 1}
```

---

## 7. Sets

Sets are unordered collections of unique items.

### Creating sets:
```python
# Empty set (NOT {})
empty_set = set()

# Set with items
fruits = {"apple", "banana", "cherry"}

print(fruits)  # {'apple', 'banana', 'cherry'}
```

### Remove duplicates:
```python
numbers = [1, 2, 2, 3, 4, 4, 5]

unique = set(numbers)
print(unique)  # {1, 2, 3, 4, 5}

# Back to list
unique_list = list(unique)
print(unique_list)  # [1, 2, 3, 4, 5]
```

### Add items:
```python
fruits = {"apple", "banana"}

fruits.add("cherry")
print(fruits)  # {'apple', 'banana', 'cherry'}
```

### Remove items:
```python
fruits = {"apple", "banana", "cherry"}

fruits.remove("banana")
print(fruits)  # {'apple', 'cherry'}
```

### Set operations:
```python
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}

# Union (all items)
print(set1 | set2)  # {1, 2, 3, 4, 5, 6}

# Intersection (common items)
print(set1 & set2)  # {3, 4}

# Difference (in set1 but not set2)
print(set1 - set2)  # {1, 2}

# Symmetric difference (not in both)
print(set1 ^ set2)  # {1, 2, 5, 6}
```

### Check membership:
```python
fruits = {"apple", "banana", "cherry"}

print("apple" in fruits)    # True
print("grape" in fruits)    # False
```

---

## 8. Practice Problems

### Problem 1: Contact Book
```python
contacts = {}

while True:
    print("\n1. Add Contact")
    print("2. Search Contact")
    print("3. Delete Contact")
    print("4. List All")
    print("5. Exit")

    choice = input("Choose: ")

    if choice == "1":
        name = input("Name: ")
        phone = input("Phone: ")
        contacts[name] = phone
        print("Contact added!")

    elif choice == "2":
        name = input("Name: ")
        if name in contacts:
            print(f"{name}: {contacts[name]}")
        else:
            print("Contact not found!")

    elif choice == "3":
        name = input("Name: ")
        if name in contacts:
            del contacts[name]
            print("Contact deleted!")
        else:
            print("Contact not found!")

    elif choice == "4":
        if contacts:
            for name, phone in contacts.items():
                print(f"{name}: {phone}")
        else:
            print("No contacts!")

    elif choice == "5":
        print("Goodbye!")
        break
```

### Problem 2: Group Words by Length
```python
words = ["apple", "hi", "banana", "go", "cherry", "ok"]

grouped = {}
for word in words:
    length = len(word)
    if length not in grouped:
        grouped[length] = []
    grouped[length].append(word)

print(grouped)
# {5: ['apple'], 2: ['hi', 'go', 'ok'], 6: ['banana', 'cherry']}
```

### Problem 3: Find Common Items
```python
list1 = [1, 2, 3, 4, 5]
list2 = [4, 5, 6, 7, 8]

set1 = set(list1)
set2 = set(list2)

common = set1 & set2
print(f"Common: {common}")  # {4, 5}
```

### Problem 4: Invert Dictionary
```python
original = {"a": 1, "b": 2, "c": 3}

inverted = {v: k for k, v in original.items()}
print(inverted)  # {1: 'a', 2: 'b', 3: 'c'}
```

### Problem 5: Count Characters
```python
text = "hello world"

char_count = {}
for char in text:
    if char in char_count:
        char_count[char] += 1
    else:
        char_count[char] = 1

print(char_count)
# {'h': 1, 'e': 1, 'l': 3, 'o': 2, ' ': 1, 'w': 1, 'r': 1, 'd': 1}
```

### Problem 6: Merge Dictionaries
```python
dict1 = {"a": 1, "b": 2}
dict2 = {"b": 3, "c": 4}

merged = {**dict1, **dict2}
print(merged)  # {'a': 1, 'b': 3, 'c': 4}

# Note: dict2's value for 'b' overwrites dict1's
```

### Problem 7: Find Unique Characters
```python
text = "hello"

unique = set(text)
print(unique)  # {'h', 'e', 'l', 'o'}
```

### Problem 8: Sort Dictionary by Value
```python
scores = {"Alice": 85, "Bob": 92, "Charlie": 78}

sorted_scores = dict(sorted(scores.items(), key=lambda x: x[1], reverse=True))
print(sorted_scores)
# {'Bob': 92, 'Alice': 85, 'Charlie': 78}
```

---

## Summary

| Concept | Syntax | Example |
|---------|--------|---------|
| Create dict | `{}` or `dict()` | `{"name": "Raushan"}` |
| Access | `dict[key]` or `dict.get(key)` | `person["name"]` |
| Add/Modify | `dict[key] = value` | `person["age"] = 25` |
| Remove | `del`, `pop()`, `clear()` | `del person["age"]` |
| Keys | `dict.keys()` | `person.keys()` |
| Values | `dict.values()` | `person.values()` |
| Items | `dict.items()` | `person.items()` |
| Create set | `set()` or `{1, 2, 3}` | `fruits = {"apple"}` |
| Add to set | `add()` | `fruits.add("banana")` |
| Set ops | `\|`, `&`, `-`, `^` | `set1 \| set2` |

---

## What You Learned Today

1. ✅ Dictionaries store key-value pairs
2. ✅ Access values by key or get()
3. ✅ Add/modify with [] or update()
4. ✅ Remove with del, pop(), clear()
5. ✅ Loop through keys, values, or items
6. ✅ Sets store unique items
7. ✅ Sets have union, intersection, difference
8. ✅ Practice problems

---

## Tomorrow (Day 6)

**Functions**
- Creating functions
- Parameters and arguments
- Return values
- Default parameters
- *args and **kwargs
- Lambda functions
- Practice problems
