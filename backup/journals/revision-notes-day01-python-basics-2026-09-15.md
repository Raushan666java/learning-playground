# Revision Notes — Python Basics (Interactive Session)

**Date:** 2026-09-15
**Scope:** Python fundamentals — strings, f-strings, list comprehensions, dicts, functions.
**Method:** Question → answer → code-fix → next. (Interactive review. All worked examples verified by running.)

---

## 1. Strings + Numbers — the First Error

**❌ Never mix str and int with `+`:**

```python
name = "Raushan"
age = 26
print(name + " is " + age + " years old")   # TypeError!
```

**✅ Three fixes (use f-strings):**

```python
print(name + " is " + str(age) + " years old")    # str()
print(f"{name} is {age} years old")               # BEST — always
print("{} is {} years old".format(name, age))     # .format()
```

**Interview answer:** "How do you join text and numbers?" → **f-strings.**

**PHP→Python culture shock:** PHP auto-converts `$name . $age`; Python is strict and errors.

---

## 2. Combining Text + Computed Value (f-string with expression)

```python
price = 499
discount = 50
total = f"Total payable: {price - discount}"   # expression INSIDE braces
print(total)                                    # Total payable: 449
```

**Pattern:** text + math → wrap in `f"..."` with `{ }`.

---

## 3. List Comprehensions — the full formula

**Transform only:**

```python
prices = [200, 450, 300]
discounted = [int(p * 0.9) for p in prices]     # [180, 405, 270]
```

**Read it as:** "for every p in prices, give me p*0.9, new list."

**Transform + filter (the `if` at the END):**

```python
scores = [85, 40, 92, 61, 33, 78]
passed = [s for s in scores if s >= 60]          # [85, 92, 61, 78]
```

**Both (the golden pattern):**

```python
ages = [17, 22, 15, 30, 19]
adults = [a + 5 for a in ages if a >= 18]        # [27, 35, 24]
```

**Formula:**
```
[expr  for item in list]                # transform only
[expr  for item in list  if condition]  # transform + filter  (goes at END)
```

**PHP mapping:** comprehension = `array_map` + `array_filter` in one line.

---

## 4. Dictionaries — PHP's array, 3 traps

**Trap #1: missing key CRASHES (PHP gives null):**

```python
user = {"name": "Raushan"}
print(user["name"])      # Raushan ✅
print(user["age"])       # KeyError ❌
print(user.get("age"))   # None ✅ no crash
print(user.get("age", 0)) # 0, safe default
```

**Trap #2: keys must be QUOTED:**

```python
person = {"name": "Raushan"}     # ✅
person = {name: "Raushan"}       # ❌ NameError: name is not defined
```

**Trap #3: no dot-access on dicts:**

```python
person["name"]    # ✅
person.name       # ❌ dot-access is for classes, not dicts
```

**Iteration — keys by default:**

```python
student = {"name": "Amit", "age": 21, "branch": "CSE"}
for k in student:             # keys only → name, age, branch
for k, v in student.items():  # key + value together
```

---

## 5. The Interview Drill — word counting (NO libraries)

```python
sentence = "the cat sat on the mat and the cat slept"
counts = {}

for word in sentence.split():
    counts[word] = counts.get(word, 0) + 1   # the whole trick

most_common = max(counts, key=counts.get)    # "the" (3 times)
print(most_common)
```

**The trick:** `counts.get(word, 0) + 1` — default 0, add 1. Never crashes, no if/else.
**The bonus:** `max(counts, key=counts.get)` — "key with the largest value."
**Where it appears:** every string/token-count interview question, and RAG tokenization.

---

## 6. Functions — basics + default parameters

```python
def calc(a, b):
    return a * b + 2
print(calc(3, 4))        # 14

def calc2(a, b=10):      # b has default
    return a + b
print(calc2(5))          # 15  → default b=10 used
print(calc2(5, 20))      # 25  → 20 OVERRIDES default
```

**Default params = why FastAPI/AI framework functions "just work"** when you omit args.

**Ordering rule:** defaults must come AFTER non-defaults: `def f(a, b=10)` ✅, `def f(a=10, b)` ❌.

---

## 7. Scorecard — Python Basics ✅

| Chapter | Status |
|---|---|
| str + int error → f-strings | ✅ |
| f-string with expression | ✅ |
| List comprehensions (transform) | ✅ |
| List comprehensions (filter + both) | ✅ |
| Dict traps 1, 2, 3 | ✅ named every error |
| Dict iteration (keys vs items) | ✅ |
| Word-count interview question | ✅ |
| Functions + default params | ✅ |

---

## 8. Daily Practice Plan (locked into routine)

**Morning — 5 min:** Say memorized answers ("tell me about yourself", "why hire you") from revision-notes-day01, 3x each.

**When you code — set a 15-min rule:** every script, hand-write these from memory FIRST (no copy-paste):

```python
# 1. f-string with an expression
# 2. comprehension with filter
# 3. dict .get() counter
# 4. function with default param
```

If you can write those 4 lines from memory, Python basics is certified.

---

## 9. Key Takeaways

1. Python is strict: str+int errors, missing keys crash, unquoted keys break. PHP forgives, Python fails — that deliberateness is WHY it's the language of AI.
2. `.get()` + `max(key=...)` is the interview-grade dict pattern.
3. Everything is expressible as `[expr for item in list if cond]` — one line beats a for-loop in interviews.
4. f-strings are the ONE answer for all string-plus-number questions.

---

## 10. Next Session — Data Structures (DSA)

**Same interactive method, day-one interview round. Preview:**

1. "Find the two numbers in an array that sum to a target" → dict trick (reuses today's `.get`)
2. Two-pointer technique (sorted array problems)
3. Array rotation, subarray max, frequency maps
4. Time/space complexity in interview terms ("O(n) but memory O(n)")

Start fresh tomorrow: 5-min English drill → Python-basics-from-memory → first DSA question.