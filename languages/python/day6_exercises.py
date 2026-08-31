"""
Day 6 Exercises: File I/O and Exceptions (FILL-IN-THE-BLANK)
Replace every `____` with the missing code. Do NOT delete anything else.
Run:  python day6_exercises.py      (see your outputs)
Grade: python check_answers.py day6 (auto-score, instant feedback)
Peek at day6_answers.py ONLY after you attempt each one.
"""


# EXERCISE 1: Write lines to a file, then read them back
# TODO: fill the 2 blanks
def write_and_read(lines):
    with open("grader_tmp.txt", "w", encoding="utf-8") as f:
        for line in lines:
            f.write(line + "\n")  # BLANK 1: what goes at end of each line?

    with open("grader_tmp.txt", "r", encoding="utf-8") as f:
        return f.read()  # BLANK 2: read whole file as one string


# EXERCISE 2: Count words and characters in a file
# TODO: fill the 2 blanks
def count_words(filename):
    with open(filename, "r", encoding="utf-8") as f:
        text = f.read()  # whole file in one gulp
    words = text.split()  # BLANK 1: split text on spaces -> list of words
    return len(words), len(text)  # BLANK 2: length of the full text (characters)


# EXERCISE 3: Safe divide (never crash on division by zero)
# TODO: fill the blank
def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:  # BLANK 1: which error does dividing by zero raise?
        return None


# EXERCISE 4: Convert text to int, then divide by n. Handle 2 errors.
# TODO: fill the 2 blanks
def parse_and_divide(text, n):
    try:
        number = int(text)
        return number / n
    except ValueError:  # BLANK 1: error when int("abc") fails
        print("Invalid number")
        return None
    except ZeroDivisionError:  # BLANK 2: error when number / 0 fails
        print("Division by zero")
        return None


# EXERCISE 5: Custom exception for negative numbers
# TODO: fill the 2 blanks
class NegativeNumberError(Exception):  # BLANK 1: every custom exception extends this
    pass


def check_positive(n):
    if n < 0:
        raise NegativeNumberError("Number must be positive")  # BLANK 2: raise your custom error
    return n


# EXERCISE 6: Read a CSV file, compute each student's average
# Input file "students.csv" lines like:  Raushan,85,92,78
# Return list of (name, average)
# TODO: fill the 4 blanks
def grade_report(filename):
    report = []
    with open(filename, "r", encoding="utf-8") as f:
        for line in f:
            parts = line.strip().split(",")  # BLANK 1: split on comma
            name = parts[0]
            grades = [int(g) for g in parts[1:]]  # BLANK 2: convert each grade
            average = sum(grades) / len(grades)  # BLANK 3: divide by number of grades
            report.append((name, average))  # BLANK 4: add the tuple
    return report


# ---------------------------------------------------------------------------
# DEMO (runs only when you execute the file directly - ignored by the grader)
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    print("=" * 50)
    print("AUTO-DEMO - run your exercises here to see output")
    print("=" * 50)

    dm = lines = ["Name: Raushan", "Age: 25", "City: Dubai"]
    print("EX1 output:", repr(write_and_read(dm)))

    with open("count_demo.txt", "w", encoding="utf-8") as f:
        f.write("hello world python")
    print("EX2 output:", count_words("count_demo.txt"))

    print("EX3 output:", safe_divide(10, 2), safe_divide(10, 0))
    print("EX4 output:", parse_and_divide("42", 2))
    print("EX5 output:", check_positive(5), "| negative is skipped (raises)")

    with open("students.csv", "w", encoding="utf-8") as f:
        f.write("Raushan,85,92,78\nAlice,90,88,95\nBob,70,75,80\n")
    print("EX6 output:", grade_report("students.csv"))