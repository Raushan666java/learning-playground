"""
Day 2: Control Flow - if/elif/else, for loops, while loops
Scientific Method: Observe → Hypothesize → Experiment → Analyze → Conclude
"""

print("=" * 60)
print("EXPERIMENT 1: Basic if/elif/else")
print("=" * 60)

temperature = 35

if temperature > 30:
    print("It's hot!")
    print("Drink water")
elif temperature > 20:
    print("It's nice!")
else:
    print("It's cold!")
    print("Wear a jacket")

print("End of program")
print()

# QUESTION: What happens if temperature is 25?
print("EXPERIMENT 1b: Change temperature to 25 and run again")
temperature = 25
if temperature > 30:
    print("It's hot!")
    print("Drink water")
elif temperature > 20:
    print("It's nice!")
else:
    print("It's cold!")
    print("Wear a jacket")
print()

print("=" * 60)
print("EXPERIMENT 2: For loops - range()")
print("=" * 60)

# range(5) generates numbers 0, 1, 2, 3, 4
for i in range(5):
    print(f"i = {i}")

print()

# QUESTION: What does range(2, 7) produce?
print("EXPERIMENT 2b: range(2, 7)")
for i in range(2, 7):
    print(f"i = {i}")

print()

print("=" * 60)
print("EXPERIMENT 3: For loops - iterating over list")
print("=" * 60)

fruits = ["apple", "banana", "cherry", "date"]

for fruit in fruits:
    print(f"I like {fruit}")

print()

# QUESTION: What happens if we use index?
print("EXPERIMENT 3b: Using enumerate()")
for index, fruit in enumerate(fruits):
    print(f"Fruit {index}: {fruit}")

print()

print("=" * 60)
print("EXPERIMENT 4: While loops")
print("=" * 60)

count = 0
while count < 5:
    print(f"count = {count}")
    count += 1  # Same as count = count + 1

print("Loop finished!")
print()

# QUESTION: What happens if we forget count += 1?
print("EXPERIMENT 4b: Infinite loop (commented out)")
# Uncomment the next lines to see infinite loop:
# count = 0
# while count < 5:
#     print(f"count = {count}")
#     # Missing count += 1 - this would run forever!

print()

print("=" * 60)
print("EXPERIMENT 5: Nested loops")
print("=" * 60)

# Multiplication table
for i in range(1, 4):
    for j in range(1, 4):
        print(f"{i} x {j} = {i * j}")
    print()  # Empty line after each row

print()

print("=" * 60)
print("EXPERIMENT 6: break and continue")
print("=" * 60)

# break - stop the loop early
print("Using break:")
for i in range(10):
    if i == 5:
        print("Found 5! Breaking...")
        break
    print(f"i = {i}")

print()

# continue - skip to next iteration
print("Using continue:")
for i in range(10):
    if i % 2 == 0:  # Skip even numbers
        continue
    print(f"Odd number: {i}")

print()

print("=" * 60)
print("EXPERIMENT 7: if with logical operators")
print("=" * 60)

age = 25
income = 50000

if age >= 18 and income >= 30000:
    print("Loan approved!")

if age < 18 or income < 30000:
    print("Loan denied!")

if not (age < 18):
    print("You are an adult")

print()

print("=" * 60)
print("SUMMARY: Control Flow Rules")
print("=" * 60)
print("""
1. if/elif/else: Only ONE block executes
   - Python checks conditions top to bottom
   - First True condition wins
   - else is optional

2. for loops: Repeat N times
   - range(N) = 0 to N-1
   - range(start, end) = start to end-1
   - for item in list: iterates over each item

3. while loops: Repeat while condition is True
   - Be careful of infinite loops!
   - Always update the condition variable

4. break: Exit the loop immediately
5. continue: Skip to next iteration
6. Nested loops: Loop inside a loop
""")
