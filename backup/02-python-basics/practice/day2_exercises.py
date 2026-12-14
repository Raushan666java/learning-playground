"""
Day 2 Exercises: Control Flow
Practice these to solidify your understanding.
Scientific Method: Predict → Run → Analyze
"""

print("=" * 60)
print("EXERCISE 1: Basic if/else")
print("=" * 60)

# TODO: Complete this code
# Check if a number is positive, negative, or zero
number = 10

# Your code here:
if number > 0:
    print("Positive")
elif number == 0:
    print("Zero")
else:
    print("Negative")

print()

print("=" * 60)
print("EXERCISE 2: For loop range")
print("=" * 60)

# TODO: Print numbers from 1 to 10 (inclusive)
# Hint: range(1, 11) gives you 1, 2, 3, ..., 10

# Your code here:
for i in range(1,11):
    print(i)


print()

print("=" * 60)
print("EXERCISE 3: Sum of numbers")
print("=" * 60)

# TODO: Calculate sum of numbers from 1 to 100
# Expected output: 5050
total = 0

# Your code here:
for i in range(1, 101):
    total += i

print(f"Sum = {total}")

print()

print("=" * 60)
print("EXERCISE 4: While loop - countdown")
print("=" * 60)

# TODO: Print countdown from 10 to 1, then "Go!"

# Your code here:
countdown = 10

while countdown >=1:
    print(countdown)
    countdown -= 1
print("Go!")


print()

print("=" * 60)
print("EXERCISE 5: Nested loops - pattern")
print("=" * 60)

# TODO: Print this pattern:
# *
# **
# ***
# ****
# *****

# Your code here:
for i in range(1,6):
    for j in range(i):
        print("*",end="")
    print()


print()

print("=" * 60)
print("EXERCISE 6: break and continue")
print("=" * 60)

# TODO: Print all numbers from 1 to 20 that are NOT divisible by 3
# Expected output: 1, 2, 4, 5, 7, 8, 10, 11, 13, 14, 16, 17, 19, 20

# Your code here:
for i in range(1,21):
    if i%3 == 0:
        continue
    print(i)

print()

print("=" * 60)
print("EXERCISE 7: FizzBuzz (Interview Classic!)")
print("=" * 60)

# TODO: Print numbers from 1 to 30
# But:
# - If divisible by 3, print "Fizz" instead of the number
# - If divisible by 5, print "Buzz" instead of the number
# - If divisible by both 3 and 5, print "FizzBuzz"
# - Otherwise, print the number

# Expected output: 1, 2, Fizz, 4, Buzz, Fizz, 7, 8, Fizz, Buzz, 11, Fizz, 13, 14, FizzBuzz, ...

# Your code here:
for i in range(1,31):
    if i%3 == 0 and i%5 == 0:
        print("FizzBuzz")
    elif i%3 == 0:
        print("Fizz")
    elif i%5 == 0:
        print("Buzz")
    else:
        print(i)
    


print()

print("=" * 60)
print("EXERCISE 8: Grade calculator")
print("=" * 60)

# TODO: Given a list of student scores, calculate average and print grade
scores = [85, 92, 78, 95, 88, 76, 91, 83]

# Grade rules:
# Average >= 90: A
# Average >= 80: B
# Average >= 70: C
# Average >= 60: D
# Average < 60: F

# Your code here:
# 1. Calculate average
# 2. Determine grade
# 3. Print "Average: XX, Grade: Y"

total = sum(scores)
avg = total / len(scores)
print(f"Average: {avg}")
for score in scores:    
    if score >= 90:
        print("Grade: A")
    elif score >= 80:
        print("Grade: B")
    elif score >= 70:
        print("Grade: C")
    elif score >= 60:
        print("Grade: D")
    else:
        print("Grade: F")
print()

print("=" * 60)
print("EXERCISE 9: Find maximum (Interview Classic!)")
print("=" * 60)

# TODO: Find the maximum value in a list WITHOUT using max() function
numbers = [23, 45, 12, 67, 89, 34, 56, 78]

# Your code here:
# Hint: Assume first element is max, then compare with each other
current = numbers[0]
for number in numbers:
    if number > current:
        current = number
print(f"Maximum value: {current}")  

print()

print("=" * 60)
print("EXERCISE 10: Prime checker")
print("=" * 60)

# TODO: Check if a number is prime
# A prime number is only divisible by 1 and itself

def is_prime(n):
    for i in range(2,n):
        if n%i == 0:
            return False
    return True
    # Return True if n is prime, False otherwise
    pass

# Test your function:
print(f"Is 7 prime? {is_prime(7)}")  # Should print True
print(f"Is 10 prime? {is_prime(10)}")  # Should print False
print(f"Is 1 prime? {is_prime(1)}")  # Should print False

print()
print("=" * 60)
print("COMPLETE! Run your code and check outputs.")
print("=" * 60)
