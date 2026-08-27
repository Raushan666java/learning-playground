"""
Day 6 Exercises: File I/O and Exceptions
Practice these to solidify your understanding.
Scientific Method: Predict -> Run -> Analyze
"""

print("=" * 60)
print("EXERCISE 1: Write and read a file")
print("=" * 60)

# TODO: Write your name, age, and city to a file called my_info.txt
# Then read it back and print each line
# Use 'with' and a loop

# Your code here (uncomment and complete):
# lines = ["Name: Raushan", "Age: 25", "City: Dubai"]
# with open("my_info.txt", "w", ...) as f:
#     for line in lines:
#         f.write(line + "\n")
#
# with open("my_info.txt", "r", ...) as f:
#     print(f.read())

print()

print("=" * 60)
print("EXERCISE 2: Word count from file")
print("=" * 60)

# TODO: Create a file with a few sentences.
# Read it and count total words and total characters.

# Your code here:
# 1. Write multiline text to count_words.txt
# 2. Read it back
# 3. Count words (split by space)
# 4. Count characters (len of whole string)

print()

print("=" * 60)
print("EXERCISE 3: Safe divide with try/except")
print("=" * 60)

# TODO: Write a function that safely divides a by b.
# Return None if b is zero, otherwise the result.
# Print a friendly message when b == 0.

def safe_divide(a, b):
    # Your code here:
    pass

print(f"safe_divide(10, 2) = {safe_divide(10, 2)}")
print(f"safe_divide(10, 0) = {safe_divide(10, 0)}")
print()

print("=" * 60)
print("EXERCISE 4: Catch multiple errors")
print("=" * 60)

# TODO: Convert a string to an integer AND divide it by n.
# Catch ValueError (bad string) and ZeroDivisionError separately.
# Print specific messages for each.

def parse_and_divide(text, n):
    # Your code here:
    pass

print(parse_and_divide("42", 2))   # Should print 21.0
print(parse_and_divide("abc", 2))  # Should print ValueError message
print(parse_and_divide("42", 0))   # Should print ZeroDivision message
print()

print("=" * 60)
print("EXERCISE 5: Custom exception")
print("=" * 60)

# TODO: Create a custom exception called NegativeNumberError.
# Write a function that only accepts positive numbers.
# Raise NegativeNumberError for negative input.

# Your code here:
# class NegativeNumberError(Exception):
#     pass
#
# def check_positive(n):
#     ...

print()

print("=" * 60)
print("EXERCISE 6: JSON config file")
print("=" * 60)

# TODO: Create a config.json file with database settings.
# Read it back and print each setting.
# Add one new setting and save again.

import json

# Your code here:
# config = {"host": "localhost", "port": 5432, "database": "ai_course"}
# 1. json.dump(config, f)
# 2. json.load(f)
# 3. config["user"] = "admin"
# 4. json.dump again

print()

print("=" * 60)
print("EXERCISE 7: Log file with timestamps")
print("=" * 60)

# TODO: Append timestamped log entries to app.log
# Log format: "2026-08-27 13:30:00 - <message>"
# Then read and display the log.

import datetime

def log_message(message):
    # Your code here:
    # 1. timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    # 2. Open app.log in append mode
    # 3. Write timestamp + " - " + message + "\n"
    pass

log_message("Server started")
log_message("User logged in")
log_message("Model prediction completed")

print("Log contents:")
from pathlib import Path
log_path = Path("app.log")
if log_path.exists():
    print(log_path.read_text())
else:
    print("(app.log not created yet - complete log_message() to see entries)")
print()

print("=" * 60)
print("EXERCISE 8: File exists check (pathlib)")
print("=" * 60)

# TODO: Use pathlib to safely read a file if it exists.
# If it doesn't exist, print a friendly error instead of crashing.

from pathlib import Path

def safe_read(filename):
    # Your code here:
    # path = Path(filename)
    # if path.exists(): return path.read_text()
    # else: return f"File '{filename}' not found"
    pass

print(safe_read("sample_data.txt"))  # Exists from lesson
print(safe_read("missing_xyz.txt"))  # Does not exist
print()

print("=" * 60)
print("EXERCISE 9: Copy file line by line")
print("=" * 60)

# TODO: Copy sample_data.txt to copy_data.txt
# Read source line by line, write to destination uppercase.

def copy_uppercase(source, destination):
    # Your code here:
    # with open(source, "r") as fin, open(destination, "w") as fout:
    #     for line in fin:
    #         fout.write(line.upper())
    pass

copy_uppercase("sample_data.txt", "copy_data.txt")
from pathlib import Path as _P
if _P("copy_data.txt").exists():
    with open("copy_data.txt", "r", encoding="utf-8") as f:
        print(f.read())
else:
    print("(copy_data.txt not created yet - complete copy_uppercase() first)")
print()

print("=" * 60)
print("EXERCISE 10: Student grade report (Interview-style)")
print("=" * 60)

# TODO: Read a CSV-like file, compute average per student.
# Input: students.csv with lines like:
#   Raushan,85,92,78
#   Alice,90,88,95
# Output: each student + average

import os, json

def create_students_file():
    with open("students.csv", "w", encoding="utf-8") as f:
        f.write("Raushan,85,92,78\n")
        f.write("Alice,90,88,95\n")
        f.write("Bob,70,75,80\n")

def grade_report(filename):
    # Your code here:
    # 1. Read each line
    # 2. Split by comma
    # 3. First item = name, rest = grades (convert to int)
    # 4. Compute average
    # 5. Return list of (name, average)
    pass

create_students_file()
report = grade_report("students.csv")
if report is None:
    print("  (report not generated yet - complete grade_report() first)")
else:
    for name, avg in report:
        print(f"  {name}: {avg}")

print()
print("=" * 60)
print("COMPLETE! Run your code and check outputs.")
print("=" * 60)