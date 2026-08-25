# Day 1: Python Fundamentals
# AI/ML Engineer Learning Path - Complete Beginner

# ============================================
# LESSON 1: Variables and Data Types
# ============================================

# A variable is a container that stores data
# Think of it as a labeled box

# Creating variables (no need to declare type - Python figures it out)
name = "Raushan"          # String (text)
age = 25                  # Integer (whole number)
height = 5.9              # Float (decimal number)
is_student = True         # Boolean (True/False)

# Print outputs
print("Name:", name)
print("Age:", age)
print("Height:", height)
print("Is Student:", is_student)

# Check the type of a variable
print("Type of name:", type(name))
print("Type of age:", type(age))

# ============================================
# LESSON 2: Basic Operations
# ============================================

# Math operations
a = 10
b = 3

print("\n--- Math Operations ---")
print("Addition:", a + b)        # 13
print("Subtraction:", a - b)     # 7
print("Multiplication:", a * b)  # 30
print("Division:", a / b)        # 3.333...
print("Floor Division:", a // b) # 3 (removes decimal)
print("Modulus:", a % b)         # 1 (remainder)
print("Power:", a ** b)          # 1000 (10 * 10 * 10)

# String operations
first_name = "Raushan"
last_name = "Kumar"

full_name = first_name + " " + last_name
print("\nFull Name:", full_name)
print("Name Length:", len(full_name))
print("Uppercase:", full_name.upper())
print("Lowercase:", full_name.lower())

# ============================================
# LESSON 3: Input from User
# ============================================

# Uncomment the lines below to test (will ask for input)
# user_name = input("Enter your name: ")
# print("Hello,", user_name)

# user_age = int(input("Enter your age: "))  # Convert to integer
# print("In 10 years, you will be", user_age + 10)

# ============================================
# LESSON 4: Conditional Statements (if/else)
# ============================================

print("\n--- Conditional Statements ---")

score = 85

if score >= 90:
    grade = "A+"
    print("Excellent! Grade:", grade)
elif score >= 80:
    grade = "A"
    print("Great! Grade:", grade)
elif score >= 70:
    grade = "B"
    print("Good. Grade:", grade)
elif score >= 60:
    grade = "C"
    print("Average. Grade:", grade)
else:
    grade = "F"
    print("Need improvement. Grade:", grade)

# Comparison operators
x = 10
y = 20

print("\n--- Comparisons ---")
print("x == y:", x == y)  # Equal to
print("x != y:", x != y)  # Not equal to
print("x > y:", x > y)    # Greater than
print("x < y:", x < y)    # Less than
print("x >= 10:", x >= 10) # Greater or equal
print("x <= 5:", x <= 5)   # Less or equal

# Logical operators
age = 25
has_id = True

print("\n--- Logical Operators ---")
print("age > 18 and has_id:", age > 18 and has_id)  # Both True
print("age > 18 or has_id:", age > 18 or has_id)    # At least one True
print("not has_id:", not has_id)                     # Opposite

# ============================================
# LESSON 5: Loops
# ============================================

print("\n--- For Loop ---")

# For loop: repeat N times
for i in range(5):  # 0, 1, 2, 3, 4
    print("Count:", i)

# Loop through a list
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print("Fruit:", fruit)

print("\n--- While Loop ---")

# While loop: repeat until condition is False
count = 0
while count < 5:
    print("Count:", count)
    count += 1  # Same as count = count + 1

# ============================================
# LESSON 6: Lists (Most Important!)
# ============================================

print("\n--- Lists ---")

# A list is an ordered collection of items
numbers = [1, 2, 3, 4, 5]
names = ["Alice", "Bob", "Charlie"]

print("Numbers:", numbers)
print("First number:", numbers[0])  # Index starts at 0
print("Last number:", numbers[-1])  # -1 means last item

# Modify a list
numbers.append(6)        # Add to end
numbers.insert(0, 0)    # Add at position 0
print("After append:", numbers)

numbers.remove(3)        # Remove value 3
print("After remove:", numbers)

# List operations
print("Length:", len(numbers))
print("Sum:", sum(numbers))
print("Max:", max(numbers))
print("Min:", min(numbers))
print("Sorted:", sorted(numbers))

# ============================================
# PRACTICE EXERCISES
# ============================================

print("\n" + "="*50)
print("PRACTICE EXERCISES")
print("="*50)

# Exercise 1: Create variables for your info
my_name = "Your Name"
my_age = 25
my_city = "Your City"
print(f"I am {my_name}, {my_age} years old, from {my_city}")

# Exercise 2: Calculate area of a rectangle
length = 10
width = 5
area = length * width
print(f"Area of rectangle: {length} x {width} = {area}")

# Exercise 3: Check if a number is even or odd
number = 7
if number % 2 == 0:
    print(f"{number} is even")
else:
    print(f"{number} is odd")

# Exercise 4: Print numbers 1 to 10
print("\nNumbers 1 to 10:")
for i in range(1, 11):
    print(i, end=" ")
print()

# Exercise 5: Sum of a list
numbers = [10, 20, 30, 40, 50]
total = sum(numbers)
print(f"Sum of {numbers} = {total}")

print("\n" + "="*50)
print("Lesson 1 Complete!")
print("Next: Lesson 2 - Functions and Modules")
print("="*50)
