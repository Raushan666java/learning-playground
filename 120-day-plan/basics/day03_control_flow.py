# Day 3: Control Flow - Making Decisions & Loops

## What You'll Learn Today
1. if statement
2. if/else statement
3. if/elif/else statement
4. Nested if
5. for loops
6. while loops
7. break and continue
8. Practice problems

---

## 1. if Statement

`if` runs code only if condition is True.

### Basic syntax:
```python
if condition:
    code to run
```

### Example:
```python
age = 20

if age >= 18:
    print("You are an adult")
    print("You can vote")
```

Output:
```
You are an adult
You can vote
```

**Important:** The code under `if` must be indented (4 spaces or 1 tab).

### Wrong indentation:
```python
age = 20
if age >= 18:
print("Adult")  # ERROR! Missing indentation
```

### Correct indentation:
```python
age = 20
if age >= 18:
    print("Adult")  # Correct!
```

---

## 2. if/else Statement

`else` runs when condition is False.

```python
age = 15

if age >= 18:
    print("You are an adult")
else:
    print("You are a minor")
    print("Wait a few more years")
```

Output:
```
You are a minor
Wait a few more years
```

### Example: Even or Odd
```python
number = int(input("Enter a number: "))

if number % 2 == 0:
    print(f"{number} is even")
else:
    print(f"{number} is odd")
```

---

## 3. if/elif/else Statement

`elif` checks multiple conditions.

```python
age = 25

if age < 13:
    print("You are a child")
elif age < 18:
    print("You are a teenager")
elif age < 65:
    print("You are an adult")
else:
    print("You are a senior citizen")
```

Output:
```
You are an adult
```

**How it works:**
1. Check if `age < 13` → False
2. Check if `age < 18` → False
3. Check if `age < 65` → True → Run this, skip rest
4. If none True → Run `else`

### Example: Grade Calculator
```python
marks = int(input("Enter marks: "))

if marks >= 90:
    grade = "A+"
elif marks >= 80:
    grade = "A"
elif marks >= 70:
    grade = "B"
elif marks >= 60:
    grade = "C"
elif marks >= 50:
    grade = "D"
else:
    grade = "F"

print(f"Your grade is {grade}")
```

---

## 4. Nested if

You can put `if` inside another `if`.

```python
age = 25
has_license = True

if age >= 18:
    if has_license:
        print("You can drive")
    else:
        print("You need a license")
else:
    print("You are too young to drive")
```

### Simplified with and:
```python
age = 25
has_license = True

if age >= 18 and has_license:
    print("You can drive")
elif age >= 18:
    print("You need a license")
else:
    print("You are too young to drive")
```

---

## 5. for Loops

`for` loop runs code for each item in a sequence.

### Basic syntax:
```python
for item in sequence:
    code to run
```

### Example: Loop through numbers
```python
for i in range(5):
    print(i)
```

Output:
```
0
1
2
3
4
```

**Note:** `range(5)` gives 0, 1, 2, 3, 4 (not 5)

### range with start and end:
```python
for i in range(2, 6):
    print(i)
```

Output:
```
2
3
4
5
```

### range with step:
```python
for i in range(0, 10, 2):  # Start, end, step
    print(i)
```

Output:
```
0
2
4
6
8
```

### Loop through string:
```python
name = "Python"

for letter in name:
    print(letter)
```

Output:
```
P
y
t
h
o
n
```

### Loop through list:
```python
fruits = ["apple", "banana", "cherry"]

for fruit in fruits:
    print(fruit)
```

Output:
```
apple
banana
cherry
```

### Loop with index:
```python
fruits = ["apple", "banana", "cherry"]

for i in range(len(fruits)):
    print(f"{i}: {fruits[i]}")
```

Output:
```
0: apple
1: banana
2: cherry
```

### Using enumerate (better):
```python
fruits = ["apple", "banana", "cherry"]

for index, fruit in enumerate(fruits):
    print(f"{index}: {fruit}")
```

---

## 6. while Loops

`while` loop runs as long as condition is True.

### Basic syntax:
```python
while condition:
    code to run
```

### Example:
```python
count = 1

while count <= 5:
    print(count)
    count += 1  # Same as count = count + 1
```

Output:
```
1
2
3
4
5
```

**Important:** You must change the condition, or loop runs forever!

### Wrong (infinite loop):
```python
count = 1
while count <= 5:
    print(count)
    # Forgot count += 1!
    # This runs forever
```

### Example: Guessing game
```python
secret_number = 7
guess = 0

while guess != secret_number:
    guess = int(input("Guess the number: "))
    if guess < secret_number:
        print("Too low!")
    elif guess > secret_number:
        print("Too high!")
    else:
        print("Correct!")
```

---

## 7. break and continue

### break: Exit the loop early

```python
for i in range(10):
    if i == 5:
        break  # Exit loop when i is 5
    print(i)
```

Output:
```
0
1
2
3
4
```

### continue: Skip to next iteration

```python
for i in range(10):
    if i % 2 == 0:  # If even number
        continue  # Skip this iteration
    print(i)
```

Output:
```
1
3
5
7
9
```

### Example: Find first prime number
```python
for num in range(2, 100):
    is_prime = True
    for i in range(2, num):
        if num % i == 0:
            is_prime = False
            break
    if is_prime:
        print(f"First prime number is: {num}")
        break
```

Output:
```
First prime number is: 2
```

---

## 8. Practice Problems

### Problem 1: Number Classifier
```python
number = int(input("Enter a number: "))

if number > 0:
    print("Positive")
elif number < 0:
    print("Negative")
else:
    print("Zero")

if number % 2 == 0:
    print("Even")
else:
    print("Odd")
```

### Problem 2: Multiplication Table
```python
num = int(input("Enter a number: "))

for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")
```

### Problem 3: Count Characters
```python
text = input("Enter a string: ")
vowels = 0
consonants = 0

for char in text.lower():
    if char in "aeiou":
        vowels += 1
    elif char.isalpha():
        consonants += 1

print(f"Vowels: {vowels}")
print(f"Consonants: {consonants}")
```

### Problem 4: FizzBuzz
```python
# Print 1 to 20
# For multiples of 3, print "Fizz"
# For multiples of 5, print "Buzz"
# For multiples of both 3 and 5, print "FizzBuzz"

for i in range(1, 21):
    if i % 3 == 0 and i % 5 == 0:
        print("FizzBuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)
```

### Problem 5: Simple Calculator with Loop
```python
while True:
    print("\n--- Calculator ---")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Exit")

    choice = input("Choose (1-5): ")

    if choice == "5":
        print("Goodbye!")
        break

    if choice in ["1", "2", "3", "4"]:
        num1 = float(input("First number: "))
        num2 = float(input("Second number: "))

        if choice == "1":
            print(f"Result: {num1 + num2}")
        elif choice == "2":
            print(f"Result: {num1 - num2}")
        elif choice == "3":
            print(f"Result: {num1 * num2}")
        elif choice == "4":
            if num2 != 0:
                print(f"Result: {num1 / num2}")
            else:
                print("Cannot divide by zero!")
    else:
        print("Invalid choice!")
```

### Problem 6: Pattern Printer
```python
rows = int(input("Enter number of rows: "))

for i in range(1, rows + 1):
    print("* " * i)
```

Output (rows=5):
```
* 
* * 
* * * 
* * * * 
* * * * * 
```

### Problem 7: Find Largest Number
```python
numbers = [23, 45, 12, 67, 34, 89, 56]

largest = numbers[0]

for num in numbers:
    if num > largest:
        largest = num

print(f"Largest number is: {largest}")
```

### Problem 8: Reverse a String
```python
text = input("Enter a string: ")
reversed_text = ""

for char in text:
    reversed_text = char + reversed_text

print(f"Reversed: {reversed_text}")
```

---

## Summary

| Concept | Syntax | Example |
|---------|--------|---------|
| if | `if condition:` | `if x > 0:` |
| else | `else:` | `else:` |
| elif | `elif condition:` | `elif x > 10:` |
| for loop | `for item in seq:` | `for i in range(5):` |
| while loop | `while condition:` | `while x < 10:` |
| range | `range(start, end, step)` | `range(0, 10, 2)` |
| break | `break` | Exit loop |
| continue | `continue` | Skip iteration |

---

## What You Learned Today

1. ✅ if/elif/else makes decisions
2. ✅ Code under if must be indented
3. ✅ for loop runs for each item
4. ✅ while loop runs while condition is True
5. ✅ break exits loop early
6. ✅ continue skips to next iteration
7. ✅ You can nest if statements
8. ✅ Practice problems

---

## Tomorrow (Day 4)

**Lists**
- Creating lists
- Adding/removing items
- Slicing
- List methods
- Nested lists
- Practice problems
