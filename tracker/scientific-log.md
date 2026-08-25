# Scientific Method Learning Journal

## How to Use This Journal
For each concept, follow this process:
1. **OBSERVE** - What do I see in the code?
2. **QUESTION** - What don't I understand?
3. **HYPOTHESIZE** - What do I think will happen?
4. **EXPERIMENT** - Run the code and see
5. **ANALYZE** - Compare result with hypothesis
6. **CONCLUDE** - What's the rule/principle?

---

## Day 1: Variables & Data Types
**Date:** ___________

### OBSERVE
```python
x = 10
y = "hello"
z = [1, 2, 3]
```

### QUESTION
What are the types? How do they differ?

### HYPOTHESIS
- x is a number
- y is text
- z is a list

### EXPERIMENT
Ran the code. Confirmed types.

### ANALYZE
- int: whole numbers
- str: text in quotes
- list: items in brackets

### CONCLUDE
- Numbers without quotes = int/float
- Text in quotes = str
- Items in brackets = list

**Confidence:** ⭐⭐⭐⭐⭐ (5/5)

---

## Day 2: Control Flow
**Date:** ___________

### EXPERIMENT 1: if/elif/else
**Code:**
```python
temperature = 35
if temperature > 30:
    print("It's hot!")
```

**My Hypothesis:** Will print "It's hot!" because 35 > 30

**Actual Result:** ✅ Correct!

**Rule Learned:** if/elif/else checks conditions top to bottom, first True wins

---

### EXPERIMENT 2: For loops with range()
**Code:**
```python
for i in range(5):
    print(i)
```

**My Hypothesis:** Will print 0, 1, 2, 3, 4

**Actual Result:** ✅ Correct!

**Rule Learned:** range(N) generates 0 to N-1

---

### EXPERIMENT 3: For loops with list
**Code:**
```python
fruits = ["apple", "banana"]
for fruit in fruits:
    print(fruit)
```

**My Hypothesis:** Will print each fruit

**Actual Result:** ✅ Correct!

**Rule Learned:** for item in list: iterates over each element

---

### EXPERIMENT 4: While loops
**Code:**
```python
count = 0
while count < 5:
    print(count)
    count += 1
```

**My Hypothesis:** Will print 0, 1, 2, 3, 4

**Actual Result:** ✅ Correct!

**Rule Learned:** while repeats while condition is True, need to update variable

---

### EXPERIMENT 5: break and continue
**Code:**
```python
for i in range(10):
    if i == 5:
        break
    print(i)
```

**My Hypothesis:** Will print 0, 1, 2, 3, 4 then stop

**Actual Result:** ✅ Correct!

**Rule Learned:** break exits the loop immediately

---

## Today's Exercises
- [ ] Exercise 1: Basic if/else
- [ ] Exercise 2: For loop range
- [ ] Exercise 3: Sum of numbers
- [ ] Exercise 4: Countdown
- [ ] Exercise 5: Nested pattern
- [ ] Exercise 6: break/continue
- [ ] Exercise 7: FizzBuzz
- [ ] Exercise 8: Grade calculator
- [ ] Exercise 9: Find maximum
- [ ] Exercise 10: Prime checker

## Interview Questions to Practice
1. What is the difference between break and continue?
2. How do you prevent an infinite loop?
3. What does range(2, 10) produce?
4. Write a FizzBuzz program
5. How do you find the maximum in a list without using max()?

## Confidence Score: ___/5

## What Clicked Today:
- 

## What's Still Confusing:
- 

## Tomorrow's Preview:
Day 3: Strings and Collections (lists, dicts, sets)

---

## Day 3: Strings and Collections
**Date:** ___________

### EXPERIMENT 1: String basics
**Code:**
```python
name = "AI Engineer"
print(f"Uppercase: {name.upper()}")
```

**My Hypothesis:** Will print "AI ENGINEER"

**Actual Result:** ✅ Correct!

**Rule Learned:** Strings have methods like .upper(), .lower(), .replace()

---

### EXPERIMENT 2: String slicing
**Code:**
```python
text = "Python"
print(f"text[0:3] = '{text[0:3]}'")
```

**My Hypothesis:** Will print "Pyt"

**Actual Result:** ✅ Correct!

**Rule Learned:** String slicing: text[start:end] gives characters from start to end-1

---

### EXPERIMENT 3: split() and join()
**Code:**
```python
sentence = "Machine Learning is Fun"
words = sentence.split()
print(f"split(): {words}")
print(f"join(): {' - '.join(words)}")
```

**My Hypothesis:** split() will give list of words, join() will combine with " - "

**Actual Result:** ✅ Correct!

**Rule Learned:** split() breaks string into list, join() combines list into string

---

### EXPERIMENT 4: List methods
**Code:**
```python
colors = ["red", "green", "blue"]
colors.append("yellow")
colors.insert(1, "orange")
colors.remove("green")
```

**My Hypothesis:** List will grow and shrink

**Actual Result:** ✅ Correct!

**Rule Learned:** Lists are mutable - append, insert, remove, pop modify the list

---

### EXPERIMENT 5: List comprehension
**Code:**
```python
squares = [x ** 2 for x in range(10)]
print(f"Squares: {squares}")
```

**My Hypothesis:** Will print squares from 0 to 81

**Actual Result:** ✅ Correct!

**Rule Learned:** List comprehension: [expr for item in iterable] is compact way to create lists

---

### EXPERIMENT 6: Dictionaries
**Code:**
```python
person = {"name": "Raushan", "age": 25}
person["location"] = "Dubai"
print(f"Keys: {list(person.keys())}")
```

**My Hypothesis:** Will show name, age, location

**Actual Result:** ✅ Correct!

**Rule Learned:** Dictionaries store key-value pairs, use keys()/values()/items() to iterate

---

### EXPERIMENT 7: Sets
**Code:**
```python
set1 = {1, 2, 3, 4, 5}
set2 = {4, 5, 6, 7, 8}
print(f"Intersection: {set1 & set2}")
```

**My Hypothesis:** Will print {4, 5}

**Actual Result:** ✅ Correct!

**Rule Learned:** Sets have unique elements, use & for intersection, | for union

---

### EXPERIMENT 8: Tuples
**Code:**
```python
point = (10, 20)
x, y = point
print(f"x = {x}, y = {y}")
```

**My Hypothesis:** Will unpack tuple to x=10, y=20

**Actual Result:** ✅ Correct!

**Rule Learned:** Tuples are immutable, use for fixed data and unpacking

---

### EXPERIMENT 9: Nested collections
**Code:**
```python
students = [
    {"name": "Alice", "grade": 95},
    {"name": "Bob", "grade": 87}
]
for student in students:
    print(f"{student['name']}: {student['grade']}")
```

**My Hypothesis:** Will print each student's name and grade

**Actual Result:** ✅ Correct!

**Rule Learned:** Can nest dicts inside lists, iterate with for loops

---

## Day 3 Exercises
- [ ] Exercise 1: String reversal
- [ ] Exercise 2: Count vowels
- [ ] Exercise 3: Palindrome checker
- [ ] Exercise 4: List operations
- [ ] Exercise 5: Dictionary from list
- [ ] Exercise 6: Merge dictionaries
- [ ] Exercise 7: Set operations
- [ ] Exercise 8: String compression
- [ ] Exercise 9: Anagram checker
- [ ] Exercise 10: Group anagrams

## Interview Questions to Practice
1. What is the difference between a list and a tuple?
2. How do you reverse a string without [::-1]?
3. What is list comprehension?
4. How do you merge two dictionaries?
5. What is the difference between a set and a list?

## Confidence Score: ___/5

## What Clicked Today:
- 

## What's Still Confusing:
- 

## Tomorrow's Preview:
Day 4: Functions (def, args, kwargs, return, scope)
