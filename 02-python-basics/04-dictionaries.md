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

### Q6: What is the difference between get() and setdefault()?
**Answer:**
- `get()`: Returns default if key not present, doesn't modify dictionary
- `setdefault()`: Returns default if key not present, AND adds it to dictionary

```python
d = {}

# get() - doesn't modify
print(d.get("a", 0))  # 0
print(d)              # {} (unchanged)

# setdefault() - modifies
print(d.setdefault("a", 0))  # 0
print(d)                     # {'a': 0} (added!)
```

### Q7: What happens if a key doesn't exist?
**Answer:**
- Direct access raises KeyError
- Use `get()` to avoid error
- Use `setdefault()` to provide default value

```python
d = {"a": 1}
# print(d["b"])  # ❌ KeyError: 'b'
print(d.get("b", 0))   # 0 (safe)
print(d.get("b"))      # None (safe)
```

### Q8: How to merge two dictionaries?
**Answer:**
```python
# Python 3.5+
d1 = {"a": 1, "b": 2}
d2 = {"b": 3, "c": 4}
merged = {**d1, **d2}
print(merged)  # {'a': 1, 'b': 3, 'c': 4}

# Python 3.9+
merged = d1 | d2
print(merged)  # {'a': 1, 'b': 3, 'c': 4}

# update() method (modifies in place)
d1.update(d2)
print(d1)  # {'a': 1, 'b': 3, 'c': 4}
```

### Q9: What is a defaultdict?
**Answer:** Dictionary subclass that provides default value for missing keys.

```python
from collections import defaultdict

# With normal dict
d = {}
# d["a"] += 1  # ❌ KeyError

# With defaultdict
dd = defaultdict(int)  # Defaults to 0
dd["a"] += 1
print(dd["a"])  # 1
print(dd["b"])  # 0 (auto-created)

dd_list = defaultdict(list)  # Defaults to []
dd_list["a"].append(1)
print(dd_list["a"])  # [1]
```

### Q10: How to count frequency using dictionary?
**Answer:**
```python
# Method 1: Using get()
def count_freq(lst):
    freq = {}
    for x in lst:
        freq[x] = freq.get(x, 0) + 1
    return freq

# Method 2: Using defaultdict
from collections import defaultdict
def count_freq2(lst):
    freq = defaultdict(int)
    for x in lst:
        freq[x] += 1
    return dict(freq)

# Method 3: Using Counter (best)
from collections import Counter
print(Counter([1, 2, 2, 3, 3, 3]))  # Counter({3: 3, 2: 2, 1: 1})
```

### Q11: How to sort a dictionary?
**Answer:**
```python
d = {"c": 3, "a": 1, "b": 2}

# By keys
sorted_keys = dict(sorted(d.items()))
print(sorted_keys)  # {'a': 1, 'b': 2, 'c': 3}

# By values
sorted_by_value = dict(sorted(d.items(), key=lambda x: x[1]))
print(sorted_by_value)  # {'a': 1, 'b': 2, 'c': 3}

# By values descending
desc = dict(sorted(d.items(), key=lambda x: x[1], reverse=True))
print(desc)  # {'c': 3, 'b': 2, 'a': 1}
```

### Q12: What is the difference between dict.items() and dict.iteritems()?
**Answer:** `iteritems()` was removed in Python 3. `items()` returns a view in Python 3 (like an iterator, but can be iterated multiple times).

### Q13: What happens when you flip a dictionary (keys become values)?
**Answer:**
```python
d = {"a": 1, "b": 2, "c": 3}

# Flip (values become keys)
flipped = {v: k for k, v in d.items()}
print(flipped)  # {1: 'a', 2: 'b', 3: 'c'}

# Careful: If values are not unique, last one wins
d2 = {"a": 1, "b": 1}
print({v: k for k, v in d2.items()})  # {1: 'b'}
```

### Q14: What is a ChainMap?
**Answer:** Combines multiple dictionaries into a single view for lookups.

```python
from collections import ChainMap

defaults = {"theme": "light", "font": "Arial"}
user_config = {"theme": "dark"}

config = ChainMap(user_config, defaults)
print(config["theme"])  # dark (user override)
print(config["font"])   # Arial (from defaults)
```

### Q15: How to handle nested dictionaries?
**Answer:**
```python
data = {"user": {"name": "Raushan", "address": {"city": "Delhi"}}}

# Safe access
def get_nested(d, *keys):
    result = d
    for key in keys:
        if isinstance(result, dict) and key in result:
            result = result[key]
        else:
            return None
    return result

print(get_nested(data, "user", "name"))  # Raushan
print(get_nested(data, "user", "address", "city"))  # Delhi
print(get_nested(data, "user", "phone"))  # None
```

---

## 11. 50+ Practice Problems

### Easy (15 Problems)
```python
# 1. Access value safely
def safe_get(d, key):
    return d.get(key, "Not found")

# 2. Add key-value pair
def add_pair(d, key, value):
    d[key] = value
    return d

# 3. Count keys in dict
def dict_length(d):
    return len(d)

# 4. Get all keys
def get_keys(d):
    return list(d.keys())

# 5. Get all values
def get_values(d):
    return list(d.values())

# 6. Check if key exists
def has_key(d, key):
    return key in d

# 7. Remove key
def remove_key(d, key):
    d.pop(key, None)
    return d

# 8. Remove last item
def remove_last_item(d):
    return d.popitem() if d else None

# 9. Merge dictionaries
def merge_dicts(d1, d2):
    return {**d1, **d2}

# 10. Get dict with default
def get_with_default(d, key, default=0):
    return d.get(key, default)

# 11. Check if dict is empty
def is_empty(d):
    return len(d) == 0

# 12. Copy dictionary
def copy_dict(d):
    return d.copy()

# 13. Clear dictionary
def clear_dict(d):
    d.clear()
    return d

# 14. Get value or set
def get_or_set(d, key, default):
    return d.setdefault(key, default)

# 15. Count occurrences
def count_occurrences(lst):
    return {x: lst.count(x) for x in set(lst)}
```

### Medium (20 Problems)
```python
# 16. Count letter frequency
def count_letters(s):
    freq = {}
    for c in s:
        freq[c] = freq.get(c, 0) + 1
    return freq

# 17. Most frequent element
def most_frequent(d):
    if not d:
        return None
    return max(d, key=d.get)

# 18. Find keys with maximum value
def max_value_keys(d):
    if not d:
        return []
    max_val = max(d.values())
    return [k for k, v in d.items() if v == max_val]

# 19. Group by key
def group_by(items, key_func):
    result = {}
    for item in items:
        key = key_func(item)
        result.setdefault(key, []).append(item)
    return result

# 20. Invert dictionary
def invert_dict(d):
    return {v: k for k, v in d.items()}

# 21. Find missing keys
def missing_keys(full, partial):
    return set(full) - set(partial)

# 22. Sort by values
def sort_by_value(d):
    return dict(sorted(d.items(), key=lambda x: x[1]))

# 23. Sort by keys
def sort_by_key(d):
    return dict(sorted(d.items()))

# 24. Sum of values
def sum_values(d):
    return sum(d.values())

# 25. Product of values
def product_values(d):
    result = 1
    for v in d.values():
        result *= v
    return result

# 26. Filter by value
def filter_by_value(d, threshold):
    return {k: v for k, v in d.items() if v > threshold}

# 27. Count distinct values
def distinct_values(d):
    return len(set(d.values()))

# 28. First key-value pair
def first_pair(d):
    if not d:
        return None
    key = next(iter(d))
    return (key, d[key])

# 29. Update multiple keys
def update_many(d, updates):
    d.update(updates)
    return d

# 30. Check if two dicts equal
def dicts_equal(d1, d2):
    return d1 == d2

# 31. Frequency of frequency
def freq_of_freq(lst):
    count = {}
    for x in lst:
        count[x] = count.get(x, 0) + 1
    freq = {}
    for c in count.values():
        freq[c] = freq.get(c, 0) + 1
    return freq

# 32. Find common keys
def common_keys(d1, d2):
    return set(d1) & set(d2)

# 33. Find keys in d1 not in d2
def only_in_d1(d1, d2):
    return set(d1) - set(d2)

# 34. Nested dict access
def nested_get(d, path):
    result = d
    for key in path:
        if isinstance(result, dict) and key in result:
            result = result[key]
        else:
            return None
    return result

# 35. Count total nested keys
def count_nested_keys(d, depth=0):
    total = 0
    for key, value in d.items():
        total += 1
        if isinstance(value, dict):
            total += count_nested_keys(value, depth + 1)
    return total
```

### Hard (15 Problems)
```python
# 36. Two sum with dict (O(n))
def two_sum(nums, target):
    seen = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i
    return []

# 37. Group anagrams
def group_anagrams(words):
    from collections import defaultdict
    groups = defaultdict(list)
    for word in words:
        key = "".join(sorted(word))
        groups[key].append(word)
    return list(groups.values())

# 38. Longest substring without repeating
def length_longest_substring(s):
    seen = {}
    left = 0
    max_len = 0
    for right, char in enumerate(s):
        if char in seen and seen[char] >= left:
            left = seen[char] + 1
        seen[char] = right
        max_len = max(max_len, right - left + 1)
    return max_len

# 39. LRU cache
class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.cache = {}
        self.order = []
    
    def get(self, key):
        if key in self.cache:
            self.order.remove(key)
            self.order.append(key)
            return self.cache[key]
        return -1
    
    def put(self, key, value):
        if key in self.cache:
            self.order.remove(key)
        elif len(self.cache) >= self.capacity:
            oldest = self.order.pop(0)
            del self.cache[oldest]
        self.cache[key] = value
        self.order.append(key)

# 40. Word ladder (word → number of steps)
def word_ladder(begin, end, word_list):
    word_set = set(word_list)
    if end not in word_set:
        return 0
    from collections import deque
    queue = deque([(begin, 1)])
    while queue:
        word, steps = queue.popleft()
        if word == end:
            return steps
        for i in range(len(word)):
            for c in "abcdefghijklmnopqrstuvwxyz":
                new_word = word[:i] + c + word[i+1:]
                if new_word in word_set:
                    word_set.remove(new_word)
                    queue.append((new_word, steps + 1))
    return 0

# 41. Find all duplicates
def find_duplicates(lst):
    from collections import Counter
    return [k for k, v in Counter(lst).items() if v > 1]
```

---

## 12. Common Mistakes to Avoid

```python
# ❌ Mistake 1: Direct access to missing key
d = {"a": 1}
# print(d["b"])  # ❌ KeyError

# ✅ Correct
print(d.get("b", 0))

# ❌ Mistake 2: Using mutable default value in setdefault
d = {}
d.setdefault("key", []).append(1)
print(d)  # {'key': [1]} (BUT if called twice...)

# ❌ Mistake 3: Modifying dict while iterating
d = {"a": 1, "b": 2, "c": 3}
# for k in d:  # ❌ RuntimeError: dictionary changed size
#     del d[k]

# ✅ Correct
for k in list(d.keys()):
    del d[k]

# ❌ Mistake 4: Using list as key
# d = {[1, 2]: "value"}  # ❌ TypeError: unhashable type

# ✅ Correct
d = {(1, 2): "value"}

# ❌ Mistake 5: Not using get() or defaultdict
freq = {}
# freq[x] = freq[x] + 1  # ❌ KeyError on first access

# ✅ Correct
freq[x] = freq.get(x, 0) + 1
```

---

## 13. Quick Reference Card

```python
# Creation
d = {"a": 1, "b": 2}
d = dict(a=1, b=2)
d = dict(zip(["a", "b"], [1, 2]))
d = {k: v for k, v in list_of_pairs}

# Access
d["a"]             # Direct (raises KeyError if missing)
d.get("a", 0)      # Safe access with default
d.setdefault("a",0) # Get or add with default

# Add/Update
d["c"] = 3          # Add or update
d.update({"d": 4})  # Update multiple

# Remove
d.pop("a")          # Remove and return
d.pop("a", None)    # Safe remove
del d["a"]          # Remove by key
d.popitem()         # Remove last

# Common operations
len(d)              # Size
"a" in d            # Key existence
d.keys()            # All keys
d.values()          # All values
d.items()           # All pairs
d.copy()            # Shallow copy
d.clear()           # Remove all

# Merge
merged = {**d1, **d2}  # Python 3.5+
merged = d1 | d2       # Python 3.9+
```

---

## 14. Time Complexity Cheat Sheet

```
Operation              Complexity
──────────────────────────────────
Access (d[key])        O(1) average
Insert (d[key]=val)    O(1) average
Delete (del d[key])    O(1) average
Search (key in d)      O(1) average
len(d)                 O(1)
keys()/values()/items() O(n)
Iterating              O(n)
d.get(key)             O(1) average
d.copy()               O(n)
```

---

## 15. Summary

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
