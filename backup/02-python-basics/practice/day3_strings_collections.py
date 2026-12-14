"""
Day 3: Strings and Collections - lists, dicts, sets, tuples
Scientific Method: Observe -> Hypothesize -> Experiment -> Analyze -> Conclude
"""

print("=" * 60)
print("EXPERIMENT 1: String basics")
print("=" * 60)

name = "AI Engineer"
print(f"Original: {name}")
print(f"Length: {len(name)}")
print(f"Uppercase: {name.upper()}")
print(f"Lowercase: {name.lower()}")
print(f"Replace: {name.replace('Engineer', 'Developer')}")
print()

# QUESTION: What does split() return?
print("EXPERIMENT 1b: split() and join()")
sentence = "Machine Learning is Fun"
words = sentence.split()  # Split by space
print(f"split(): {words}")
print(f"join(): {' - '.join(words)}")
print()

print("=" * 60)
print("EXPERIMENT 2: String indexing and slicing")
print("=" * 60)

text = "Python"
print(f"text = '{text}'")
print(f"text[0] = '{text[0]}'")      # First character
print(f"text[-1] = '{text[-1]}'")     # Last character
print(f"text[0:3] = '{text[0:3]}'")   # First 3 characters
print(f"text[2:] = '{text[2:]}'")     # From index 2 to end
print(f"text[:4] = '{text[:4]}'")     # From start to index 4
print(f"text[::-1] = '{text[::-1]}'") # Reverse string
print()

print("=" * 60)
print("EXPERIMENT 3: String methods")
print("=" * 60)

email = "  User@Example.COM  "
print(f"Original: '{email}'")
print(f"strip(): '{email.strip()}'")
print(f"strip().lower(): '{email.strip().lower()}'")
print(f"startswith('  User'): {email.startswith('  User')}")
print(f"'Python' in text: {'Python' in text}")
print()

# QUESTION: What does find() return if not found?
print("EXPERIMENT 3b: find() and count()")
print(f"find('Engineer'): {text.find('Engineer')}")
print(f"find('Java'): {text.find('Java')}")  # Returns -1 if not found
print(f"count('l'): {text.count('l')}")
print()

print("=" * 60)
print("EXPERIMENT 4: Lists - mutable sequences")
print("=" * 60)

colors = ["red", "green", "blue"]
print(f"Original: {colors}")

# Add items
colors.append("yellow")  # Add to end
print(f"append('yellow'): {colors}")

colors.insert(1, "orange")  # Insert at index 1
print(f"insert(1, 'orange'): {colors}")

# Remove items
colors.remove("green")  # Remove by value
print(f"remove('green'): {colors}")

popped = colors.pop()  # Remove and return last item
print(f"pop(): {colors}, popped = {popped}")

# QUESTION: What happens if we slice a list?
print()
print("EXPERIMENT 4b: List slicing")
numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(f"numbers = {numbers}")
print(f"numbers[2:5] = {numbers[2:5]}")
print(f"numbers[::2] = {numbers[::2]}")  # Every 2nd element
print(f"numbers[::-1] = {numbers[::-1]}")  # Reverse
print()

print("=" * 60)
print("EXPERIMENT 5: List comprehensions")
print("=" * 60)

# Traditional way
squares_traditional = []
for x in range(10):
    squares_traditional.append(x ** 2)

# List comprehension way
squares = [x ** 2 for x in range(10)]
print(f"Squares: {squares}")

# With condition
evens = [x for x in range(20) if x % 2 == 0]
print(f"Evens: {evens}")

# QUESTION: Can we use if-else in comprehension?
mixed = [x if x % 2 == 0 else "odd" for x in range(10)]
print(f"Mixed: {mixed}")
print()

print("=" * 60)
print("EXPERIMENT 6: Dictionaries - key-value pairs")
print("=" * 60)

# Create dictionary
person = {
    "name": "Raushan",
    "age": 25,
    "role": "AI Engineer",
    "skills": ["Python", "ML", "DL"]
}

print(f"person = {person}")
print(f"name: {person['name']}")
print(f"skills: {person['skills']}")
print()

# Add/modify
person["location"] = "Dubai"
person["age"] = 26
print(f"After updates: {person}")
print()

# QUESTION: What does .keys(), .values(), .items() return?
print("EXPERIMENT 6b: Dictionary methods")
print(f"Keys: {list(person.keys())}")
print(f"Values: {list(person.values())}")
print(f"Items: {list(person.items())}")
print()

# Iterate over dictionary
print("Iterating:")
for key, value in person.items():
    print(f"  {key}: {value}")
print()

print("=" * 60)
print("EXPERIMENT 7: Dictionary comprehension")
print("=" * 60)

# Create dictionary from two lists
keys = ["name", "age", "city"]
values = ["Alice", 30, "Dubai"]

# Dictionary comprehension
dict_comp = {k: v for k, v in zip(keys, values)}
print(f"Dictionary: {dict_comp}")

# With condition
even_squares = {x: x**2 for x in range(10) if x % 2 == 0}
print(f"Even squares: {even_squares}")
print()

print("=" * 60)
print("EXPERIMENT 8: Sets - unique elements")
print("=" * 60)

# Create sets
set1 = {1, 2, 3, 4, 5}
set2 = {4, 5, 6, 7, 8}

print(f"set1 = {set1}")
print(f"set2 = {set2}")
print()

# Set operations
print(f"Union: {set1 | set2}")  # All elements
print(f"Intersection: {set1 & set2}")  # Common elements
print(f"Difference: {set1 - set2}")  # In set1 but not set2
print(f"Symmetric difference: {set1 ^ set2}")  # In either but not both
print()

# QUESTION: What happens with duplicates?
print("EXPERIMENT 8b: Removing duplicates")
numbers = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]
unique = list(set(numbers))
print(f"Original: {numbers}")
print(f"Unique: {unique}")
print()

print("=" * 60)
print("EXPERIMENT 9: Tuples - immutable sequences")
print("=" * 60)

# Create tuples
point = (10, 20)
rgb = (255, 128, 0)

print(f"point = {point}")
print(f"rgb = {rgb}")
print(f"point[0] = {point[0]}")

# Tuple unpacking
x, y = point
print(f"x = {x}, y = {y}")

# When to use tuples vs lists?
# Tuples: fixed data, dictionary keys, function returns
# Lists: dynamic data, need to modify
print()

print("=" * 60)
print("EXPERIMENT 10: Nested collections")
print("=" * 60)

# List of dictionaries
students = [
    {"name": "Alice", "grade": 95},
    {"name": "Bob", "grade": 87},
    {"name": "Charlie", "grade": 92}
]

print("Students:")
for student in students:
    print(f"  {student['name']}: {student['grade']}")

# Dictionary with list values
courses = {
    "AI": ["ML", "DL", "NLP"],
    "Backend": ["FastAPI", "Docker", "K8s"],
    "DSA": ["Arrays", "Trees", "Graphs"]
}

print("\nCourses:")
for course, topics in courses.items():
    print(f"  {course}: {', '.join(topics)}")
print()

print("=" * 60)
print("SUMMARY: Collection Rules")
print("=" * 60)
print("""
1. Strings: immutable, use methods like .upper(), .split(), .join()
2. Lists: mutable, ordered, use append/remove/pop/slice
3. Dicts: key-value pairs, use keys()/values()/items()
4. Sets: unique elements, use for dedup and set operations
5. Tuples: immutable, use for fixed data and unpacking

List comprehension: [expr for item in iterable if condition]
Dict comprehension: {key: value for item in iterable if condition}
Set comprehension: {expr for item in iterable}
""")
