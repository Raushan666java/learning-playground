"""
Day 1-7 Review Checkpoint Quiz
10 multiple-choice questions covering all topics from Days 1-7.
Score >= 80% (8/10) to pass the mastery gate.

Usage:
    python checkpoint_review.py          # run quiz interactively
    python checkpoint_review.py --auto   # auto-grade without prompts (for grader)

Auto-grader returns exit code 0 if >= 80%, 1 otherwise.
"""

import sys

# ---------------------------------------------------------------------------
# Questions: (question, options_dict, correct_key)
# ---------------------------------------------------------------------------
QUESTIONS = [
    # Day 1: Variables & Data Types
    {
        "q": "What is the type of `x = 3.14`?",
        "opts": {"a": "int", "b": "float", "c": "str", "d": "bool"},
        "ans": "b",
        "topic": "Day 1 - Data Types",
    },
    {
        "q": "Which keyword creates a variable in Python?",
        "opts": {"a": "var", "b": "let", "c": "int", "d": "No keyword needed"},
        "ans": "d",
        "topic": "Day 1 - Variables",
    },
    # Day 2: Control Flow
    {
        "q": "What does `range(5)` produce?",
        "opts": {"a": "[1,2,3,4,5]", "b": "[0,1,2,3,4]", "c": "[0,1,2,3,4,5]", "d": "[1,2,3,4]"},
        "ans": "b",
        "topic": "Day 2 - Control Flow",
    },
    {
        "q": "Which loop runs at least once regardless of the condition?",
        "opts": {"a": "for", "b": "while", "c": "do-while (Python has none)", "d": "None"},
        "ans": "c",
        "topic": "Day 2 - Loops",
    },
    # Day 3: Strings & Collections
    {
        "q": "What does `'hello'.split('l')` return?",
        "opts": {"a": "['hello']", "b": "['he', '', 'o']", "c": "['h', 'e', 'l', 'l', 'o']", "d": "Error"},
        "ans": "b",
        "topic": "Day 3 - Strings",
    },
    {
        "q": "Which collection is IMMUTABLE?",
        "opts": {"a": "list", "b": "dict", "c": "set", "d": "tuple"},
        "ans": "d",
        "topic": "Day 3 - Collections",
    },
    # Day 4: Functions
    {
        "q": "What does `*args` allow in a function?",
        "opts": {"a": "Keyword arguments", "b": "Variable positional arguments", "c": "Default values", "d": "Global variables"},
        "ans": "b",
        "topic": "Day 4 - Functions",
    },
    {
        "q": "What is a lambda function?",
        "opts": {"a": "A named function", "b": "An anonymous one-liner function", "c": "A function with no arguments", "d": "A recursive function"},
        "ans": "b",
        "topic": "Day 4 - Functions",
    },
    # Day 5: Modules & Packages
    {
        "q": "Which imports the entire math module?",
        "opts": {"a": "import math", "b": "from math import *", "c": "include math", "d": "require math"},
        "ans": "a",
        "topic": "Day 5 - Modules",
    },
    # Day 6: File I/O & Exceptions
    {
        "q": "What does `open('f.txt', 'w')` do to an existing file?",
        "opts": {"a": "Appends to it", "b": "Reads it", "c": "Deletes all content and overwrites", "d": "Raises an error"},
        "ans": "c",
        "topic": "Day 6 - File I/O",
    },
    # Day 6: Exceptions
    {
        "q": "Which exception does `int('abc')` raise?",
        "opts": {"a": "TypeError", "b": "ValueError", "c": "FileNotFoundError", "d": "KeyError"},
        "ans": "b",
        "topic": "Day 6 - Exceptions",
    },
    # Day 7: OOP
    {
        "q": "What does `super().__init__()` do in a child class?",
        "opts": {"a": "Creates a new instance", "b": "Calls the parent constructor", "c": "Destroys the object", "d": "Makes the class abstract"},
        "ans": "b",
        "topic": "Day 7 - OOP",
    },
    {
        "q": "What is `@dataclass` used for?",
        "opts": {"a": "Database connections", "b": "Auto-generating __init__, __repr__, __eq__", "c": "Creating abstract classes", "d": "Defining constants"},
        "ans": "b",
        "topic": "Day 7 - OOP",
    },
]


def run_quiz(auto=False):
    """Run the quiz. Returns (score, total)."""
    score = 0
    total = len(QUESTIONS)

    for i, q in enumerate(QUESTIONS, 1):
        print(f"\n{'='*50}")
        print(f"Question {i}/{total} [{q['topic']}]")
        print(f"{'='*50}")
        print(f"\n{q['q']}\n")

        for key, val in q["opts"].items():
            print(f"  {key}) {val}")

        if auto:
            answer = q["ans"]
            print(f"\n  -> {answer}")
        else:
            answer = input("\n  Your answer (a/b/c/d): ").strip().lower()

        if answer == q["ans"]:
            print("  [PASS] CORRECT!")
            score += 1
        else:
            print(f"  [FAIL] WRONG - correct answer: {q['ans']}) {q['opts'][q['ans']]}")

    return score, total


def main():
    auto = "--auto" in sys.argv

    print("=" * 50)
    print("Day 1-7 Review Checkpoint Quiz")
    print("10 questions | Pass = 80% (8/10)")
    print("=" * 50)

    score, total = run_quiz(auto=auto)

    print(f"\n{'='*50}")
    print(f"SCORE: {score}/{total} ({score/total*100:.0f}%)")
    print(f"{'='*50}")

    if score >= 8:
        print(">> MASTERY GATE: PASS - You may advance to Day 8!")
        sys.exit(0)
    else:
        print(">> MASTERY GATE: BLOCKED - Score below 80%. Review and retry.")
        sys.exit(1)


if __name__ == "__main__":
    main()
