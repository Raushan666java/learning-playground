"""
Self-Grader: instantly scores Day 6 and Day 7 exercises.
Usage:
    python check_answers.py day6      # grade Day 6 exercises
    python check_answers.py day7      # grade Day 7 exercises
    python check_answers.py all       # grade both

How it works:
  1. Detects any unfilled `____` blanks per exercise -> marks UNSOLVED.
  2. Imports your exercise file (demo block is skipped automatically).
  3. Runs hidden test cases against your functions.
  4. Prints PASS / FAIL / UNSOLVED for each, with a final score.

PASS rule: every exercise attempted (no blanks) AND all test cases pass.
If you fail a test, the expected vs actual values are printed.
"""

import importlib.util
import pathlib
import sys
import traceback
import types

HERE = pathlib.Path(__file__).parent


class _BlankToken:
    """Stand-in for any unfilled ____ so the file still imports while unsolved.

    Subclassable (class X(____)) and callable (@____), so class bases and
    decorators evaluate without crashing. Unsolved exercises are never run.
    """

    def __new__(cls, *args, **kwargs):
        if args and callable(args[0]):
            return args[0]  # decorator case: @____ returns the function unchanged
        return super().__new__(cls)


BLANK = "_BLANK_TOKEN_"


def load_module(path):
    """Import the student's file. Unfilled ____ blanks get a stand-in token."""
    src = path.read_text(encoding="utf-8").replace("____", BLANK)
    name = f"student_{path.stem.replace('-', '_')}"
    mod = types.ModuleType(name)
    mod.__file__ = str(path)
    mod.__dict__[BLANK] = _BlankToken
    exec(compile(src, str(path), "exec"), mod.__dict__)
    return mod


def exercise_sections(text):
    """Split exercise file text into {number: source_block}, stopping at the demo."""
    sections = {}
    current = None
    for line in text.split("\n"):
        if "-------" in line:
            break
        if line.startswith("# EXERCISE "):
            try:
                current = int(line.replace("# EXERCISE", "").split(":")[0].strip())
            except ValueError:
                current = None
            sections[current] = []
            continue
        if current is not None:
            sections[current].append(line)
    return {k: "\n".join(v) for k, v in sections.items()}


def has_blank(block):
    return "____" in block


def report(ex_num, result, detail=""):
    tag = {"pass": "PASS", "fail": "FAIL", "unsolved": "UNSOLVED"}.get(result, result)
    print(f"  Ex{ex_num}: {tag}" + (f"  -> {detail}" if detail else ""))
    return 1 if result == "pass" else 0


def grade_day(path, tests):
    print(f"\n########## Grading: {path.name} ##########")
    text = path.read_text(encoding="utf-8")
    sections = exercise_sections(text)

    if not sections:
        print("  Could not parse exercises. File format unexpected.")
        return

    mod = None
    try:
        mod = load_module(path)
    except Exception:
        print("  !!! Your file has an ERROR and cannot be imported:")
        traceback.print_exc()
        for n in sorted(sections):
            report(n, "fail", "file-level error")
        return

    passed = 0
    for ex_num, block in sorted(sections.items()):
        t = tests.get(ex_num)
        if t is None:
            continue
        if has_blank(block):
            report(ex_num, "unsolved")
            print("      You still have ____ blanks in this exercise.")
            continue
        try:
            actual = t(mod)
            expected = None
            if isinstance(actual, tuple) and len(actual) == 2 and isinstance(actual[1], str):
                expected = actual[1]
                ok = actual[0]
            else:
                ok = actual
            if ok:
                passed += report(ex_num, "pass")
            else:
                report(ex_num, "fail", expected or "logic incorrect")
        except Exception as e:
            report(ex_num, "fail", f"raised {type(e).__name__}: {e}")

    total = len([k for k in tests if k in sections])
    print(f"\nSCORE: {passed}/{total} exercises passing")
    if passed == total:
        print("MASTERY: PASS - you may advance.")
    else:
        print("MASTERY: BLOCKED - fix the FAIL/UNSOLVED items, re-run, then advance.")


# ---------------------------------------------------------------------------
# DAY 6 TESTS
# ---------------------------------------------------------------------------
def tests_day6():
    def ex1(m):
        out = m.write_and_read(["a", "b", "c"])
        return (out == "a\nb\nc\n", f"expected 'a\\nb\\nc\\n', got {out!r}")

    def ex2(m):
        f = HERE / "grader_words.txt"
        f.write_text("hello world python", encoding="utf-8")
        out = m.count_words(str(f))
        return (out == (3, 18), f"expected (3, 18), got {out!r}")

    def ex3(m):
        ok1 = m.safe_divide(10, 2) == 5.0
        ok2 = m.safe_divide(10, 0) is None
        return (ok1 and ok2, f"expected 5.0 and None, got {m.safe_divide(10, 2)!r}, {m.safe_divide(10, 0)!r}")

    def ex4(m):
        ok1 = m.parse_and_divide("42", 2) == 21.0
        ok2 = m.parse_and_divide("abc", 2) is None
        ok3 = m.parse_and_divide("42", 0) is None
        return (ok1 and ok2 and ok3, "expected 21.0, None, None")

    def ex5(m):
        ok1 = issubclass(m.NegativeNumberError, Exception)
        ok2 = m.check_positive(5) == 5
        try:
            m.check_positive(-1)
            ok3 = False
        except m.NegativeNumberError:
            ok3 = True
        return (ok1 and ok2 and ok3, "must subclass Exception and raise on negative")

    def ex6(m):
        f = HERE / "grade_students.csv"
        f.write_text("Raushan,85,92,78\nAlice,90,88,95\nBob,70,75,80\n", encoding="utf-8")
        out = m.grade_report(str(f))
        exp = [("Raushan", 85.0), ("Alice", 91.0), ("Bob", 75.0)]
        ok = isinstance(out, list) and all(
            isinstance(o, tuple) and abs(o[1] - e[1]) < 0.001 for o, e in zip(out, exp)
        ) and len(out) == len(exp)
        return (ok, f"expected {exp}, got {out!r}")

    return {1: ex1, 2: ex2, 3: ex3, 4: ex4, 5: ex5, 6: ex6}


# ---------------------------------------------------------------------------
# DAY 7 TESTS
# ---------------------------------------------------------------------------
def tests_day7():
    def ex1(m):
        acc = m.BankAccount("Raushan", 1000)
        acc.deposit(500)
        acc.withdraw(200)
        ok1 = acc.get_balance() == 1300
        ok2 = acc.withdraw(99999) == "Insufficient funds"
        return (ok1 and ok2, f"expected 1300 and 'Insufficient funds', got {acc.get_balance()!r}")

    def ex2(m):
        r = m.Rectangle(5, 3)
        ok = r.area == 15 and r.perimeter == 16 and str(r) == "Rectangle(width=5, height=3)"
        return (ok, f"got area={r.area}, perimeter={r.perimeter}, str={str(r)!r}")

    def ex3(m):
        mgr = m.Manager("Raushan", 25, 45000, 4)
        ok = mgr.describe() == "Raushan, age 25, salary 45000, manages 4"
        return (ok, f"got {mgr.describe()!r}")

    def ex4(m):
        t1, t2 = m.Temperature(25), m.Temperature(30)
        ok = (
            str(t1) == "25C"
            and t1 == m.Temperature(25)
            and t1 < t2
            and t1.to_fahrenheit() == 77.0
        )
        return (ok, f"got str={str(t1)!r}, fahrenheit={t1.to_fahrenheit()!r}")

    def ex5(m):
        u = m.User.from_email("raushan@example.com")
        ok = u.username == "raushan" and u.email == "raushan@example.com"
        return (ok, f"got username={u.username!r}")

    def ex6(m):
        s = m.SimpleStack()
        for c in "abc":
            s.push(c)
        ok = len(s) == 3 and s[0] == "a" and s.pop() == "c" and [x for x in s] == ["a", "b"]
        return (ok, f"got len={len(s)}, s[0]={s[0]!r}, popped={s.pop()!r}")

    return {1: ex1, 2: ex2, 3: ex3, 4: ex4, 5: ex5, 6: ex6}


def main():
    target = sys.argv[1] if len(sys.argv) > 1 else "all"
    day6 = HERE / "day6_exercises.py"
    day7 = HERE / "day7_exercises.py"

    if target in ("day6", "all"):
        grade_day(day6, tests_day6())
    if target in ("day7", "all"):
        grade_day(day7, tests_day7())


if __name__ == "__main__":
    main()