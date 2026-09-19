# Revision Notes — Day 02: Programming Fundamentals + New DSA

**Date:** 2026-09-19
**Topics:** Operators, precedence, loops (confidence-rebuild) + numeric palindrome, time/space complexity, binary search
**Method:** interactive step-by-step; user asked to rebuild basics before continuing DSA — this was the right call.

---

## PART A — OPERATORS (FOUNDATION REBUILD)

### A1. The 4 families

```
Arithmetic:   + - *  /   //   %    **
              float→3.5  int→3  rem→2  power→9
Comparison:   ==  !=  >  <  >=  <=        → True/False
Logical:      and  or  not                 (PHP: && || !)
Assignment:   =  +=  -=  *=               (x += 2 → x = x + 2)
```

### A2. The Crocodile Rule (easier than I feared)

**The open side faces the BIG number.**

```
7 > 2    mouth opens toward 7 (bigger)
2 < 7    mouth opens toward 7
```

- `>` points right → big on LEFT:  `4 > 2"
- `<` points left → big on RIGHT: `4 < 9`

4/4 correct on first shot — comparison confusion is gone.

### A3. The `/` and `//` and `%` traps

```
17 / 5  = 3.4    float division (ALWAYS float in Python)
17 // 5 = 3      floor division — drops fraction
17 % 5  = 2      remainder (palindrome hero)
17 ** 2 = 289    power
```

---

## PART B — OPERATOR PRECEDENCE (the 2 rules)

```
Rule 1: ( ) brackets ALWAYS run FIRST
Rule 2: same-level operators run LEFT → RIGHT
```

**Priority (memory hook):**
```
( )  →  **  →  * / // %  →  + -  →  comparisons  →  not  →  and  →  or
```

**Traps that bit (now fixed):**
```
2 + 3 * 4  = 2 + 12 = 14        (NOT 20)
(2 + 3) * 4 = 20
10 - 4 + 2 = 8                  (left→right: 6 + 2) NOT 4
2 * 5 % 3  = 10 % 3 = 1
2 + 3 * 4 / 2 = 2 + 12/2 = 2 + 6 = 8
```

---

## PART C — LOOPS

### C1. for vs while

```
for   → "I know how many times"   → iterate range/list
while → "I keep going until"      → condition; MUST update or infinite
```

### C2. range() — the #1 interview trap

```
range(stop)               → 0 to stop-1      range(3) → 0,1,2
range(start, stop)        → stop NOT included  range(4,8) → 4,5,6,7
range(start, stop, step)  → [1,3,5,7,9] for range(1,10,2)
range(10, 0, -3)          → 10,7,4,1  (negative step)
```

**STOP IS NEVER INCLUDED.** Say that 3 times.

**Trap I hit:** `range(1,10,2)` gives ODD numbers (starts at 1). Even = `range(2,10,2)`.

### C3. Counter pattern (loops for counting)

```python
count = 0
for i in range(1, 21):
    if i % 2 == 0:
        count += 1
print(count)   # 10 — counted evens in 1..20
```

---

## PART D — NUMERIC PALINDROME (new DSA)

**Problem:** check number is palindrome WITHOUT converting to string.

```python
def is_palindrome_num(n):
    original = n
    rev = 0
    while n > 0:
        rev = rev * 10 + (n % 10)   # peel last digit, push to front
        n //= 10                    # drop last digit
    return original == rev
```

**Trace 12321:**
```
rev: 0→1→12→123→1232→12321 ; n: 12321→1232→123→12→1→0
original 12321 == rev 12321 → True
```

**The trick in 3 moves:** `% 10` peel → `rev*10` push-front → `// 10` drop.

---

## PART E — TIME/SPACE COMPLEXITY (interview vocabulary)

**Complexity = how work grows when input grows.**

```
O(1)     same work always
O(n)     10x input = 10x work (one loop)
O(n²)    10x input = 100x work (nested loops)
O(log n) halving — 1M items ≈ 20 checks
```

**Interview phrase to memorize:**
> "I look at the number of loops. One loop is O(n), two nested loops is O(n squared). A dict lookup is O(1), so I trade memory for speed."

**Your algorithms labeled:**
| Algorithm | Time | Space |
|---|---|---|
| Two Sum dict | O(n) | O(n) |
| Two Sum naive | O(n²) | O(1) |
| Two-Pointer | O(n) | O(1) |
| Palindrome numeric | O(digits) | O(1) |
| Anagram sorted-key | O(n·k log k) | O(n) |

**log = halvings.** `log₂(16)=4` → how many times to halve 16 to 1. 8 items → 4 checks. 1024 → 10. 1M → ~20. Never memorize a table — halve it.

---

## PART F — BINARY SEARCH (new DSA)

```python
def binary_search(arr, target):
    low, high = 0, len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1       # go right — need bigger
        else:
            high = mid - 1      # go left — need smaller
    return -1
```

**It's two-pointer logic, halving instead of stepping.** Same "too big/too small" instinct as regular two-pointer.

---

## PART G — SCORECARD (what got logged today)

| Skill | Status |
|---|---|
| `<` `>` comparison | ✅ 4/4 |
| arithmetic ops / traps | ✅ 4/4 |
| precedence + L→R rule | ✅ 3/3 |
| range() stop trap | ✅ |
| negative step | ✅ |
| counter loop | ✅ |
| numeric palindrome | ✅ traced |
| complexity vocabulary | ✅ mastered |
| binary search | ✅ code |
| **DB tracking** | 8 answers logged, 11 skills mastered |

---

## PART H — TO RUN TOMORROW

1. **English drill** (10 min): 3 memorized answers out loud + *"fluent speaking"* skill in DB still says `learning`.
2. **Write these from memory** (15 min):
   - `binary_search` function
   - numeric palindrome function
   - `range()` three forms
2. **New DSA preview:** conditionals + strings toggling (e.g. FizzBuzz) — the 10-minute interview warm-up.

---

## KEY TAKEAWAYS THIS SESSION

1. "I don't understand basics" was honest and smart — foundation first, DSA later.
2. Comparison confusion is a memory trick away: **open side faces the big number.**
3. Precedence = 2 rules only: brackets first, same level = left to right.
4. `range()` stop is never included — recheck before you answer.
5. Complexity talk is memorizable and carries every follow-up question.