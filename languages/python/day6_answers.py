"""
Day 6 SAMPLE ANSWERS - File I/O and Exceptions
DO NOT read this until you have ATTEMPTED each exercise yourself.
Peek -> re-attempt -> then run `python check_answers.py day6`.
"""


# EXERCISE 1
def write_and_read(lines):
    with open("grader_tmp.txt", "w", encoding="utf-8") as f:
        for line in lines:
            f.write(line + "\n")  # "\n" = newline
    with open("grader_tmp.txt", "r", encoding="utf-8") as f:
        return f.read()  # whole file as one string


# EXERCISE 2
def count_words(filename):
    with open(filename, "r", encoding="utf-8") as f:
        text = f.read()
    words = text.split()  # split on whitespace
    return len(words), len(text)  # len(text) counts every character


# EXERCISE 3
def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:  # the exact error for division by zero
        return None


# EXERCISE 4
def parse_and_divide(text, n):
    try:
        number = int(text)
        return number / n
    except ValueError:  # int("abc") fails here
        print("Invalid number")
        return None
    except ZeroDivisionError:  # number / 0 fails here
        print("Division by zero")
        return None


# EXERCISE 5
class NegativeNumberError(Exception):  # always extend Exception
    pass


def check_positive(n):
    if n < 0:
        raise NegativeNumberError("Number must be positive")
    return n


# EXERCISE 6
def grade_report(filename):
    report = []
    with open(filename, "r", encoding="utf-8") as f:
        for line in f:
            parts = line.strip().split(",")  # tear the CSV row apart
            name = parts[0]
            grades = [int(g) for g in parts[1:]]  # string -> int
            average = sum(grades) / len(grades)  # len = how many grades
            report.append((name, average))
    return report