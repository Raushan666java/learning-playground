# Revision Notes — Day 01: Two Sum + Two-Pointer (First DSA Session)

**Date:** 2026-09-15
**Scope:** Two Sum (the #1 DSA interview question) + the Two-Pointer follow-up, taught from zero with "two fingers" metaphor after user reported not understanding.
**Method:** interactive step-by-step; every step verified before moving on.

---

## 1. Two Sum — the O(n) dict trick

**Problem:** find two numbers in a list that add to a target (no libraries).

```
arr = [3, 5, 2, 8, 11]   target = 10   → 2 + 8 ✅
```

**Naive** = two nested loops = O(n²) = rejected in interviews.

**The O(n) trick — "who completes me?":**

```python
def two_sum(arr, target):
    seen = {}
    for num in arr:
        need = target - num
        if need in seen:
            return need, num
        seen[num] = True
    return None
```

**Logic as spoken language:**
- `seen` = numbers we already passed
- for each number, ask: `need = target - num`
- if `need` is in `seen` → we found the pair (partner came earlier → printed first)
- else → remember this number and keep walking

**Walked example mentally:** `[1,4,6,3,9]` target 10 → 6's need=4 found in `{1,4}` → pair (4,6).

---

## 2. Two Sum with INDICES (the common interview version)

Interviews ask positions, not values:

```python
def two_sum_indices(arr, target):
    seen = {}
    for i, num in enumerate(arr):
        need = target - num
        if need in seen:
            return seen[need], i     # (index_of_partner_earlier, current_i)
        seen[num] = i                # store index, not True
    return None
```

**Rule:** earlier-seen index comes FIRST in the return.

- `[5,9,target14]` → 5 at idx2 seen first, 9 (idx3) finds partner → (2,3).
- `[6,3,8] target14` → 6 idx0 first, 8 idx2 → (0,2).
- `[7,1,5,9,2] target14` → (2,3) as well.

(Fixed three trace examples user solved: (2,3), (0,2), (0,3).)

---

## 3. Two-Pointer (sorted array follow-up) — no extra memory

**Requirement:** array MUST be sorted (smallest→biggest left to right).
**Core guarantee:** leftmost is always SMALLEST remaining, rightmost is always BIGGEST remaining.

**Metaphor:** two fingers on the list.

```
[1, 4, 6, 9]
 ↑        ↑
 L        R
1 + 9 = 10   (target 10 → WIN)
```

**The three rules (memorize exactly):**
```
sum too small → move LEFT  finger RIGHT (toward bigger)
sum too big   → move RIGHT finger LEFT  (toward smaller)
sum equal     → WIN
```

**Walked example (target 16):**
```
[3, 6, 10, 15, 21]  target 16
3+21=24 too big  → R left
3+15=18 too big  → R left
3+10=13 too small→ L right
6+10=16 ✅  (pair 6,10)
```

**Why sorted only?**
- Sorted → every move has a KNOWN effect; left move = bigger, right move = smaller.
- Unsorted `[7,1,5,9,2]` → "too small → move L" lands on smaller values and misses pair 5+9. No guarantee → no two-pointer.

---

## 4. User Performance Notes (learn how you learned)

- When the topic felt unclear, the fix was: DROP the code, use fingers + plain numbers, verify each step. That worked.
- Strong points: understood sorted = small→big; understood "which finger to move" and "which direction" instantly; finished the final trace without a mistake.
- Knowing "why sorted" is what separates answers: it's the "guarantee" idea.
- When a question is unclear, ask. Saying "I don't understand" is a skill, not a failure.

---

## 5. Session Plan for Tomorrow (DSA Day 2)

**Preview:**
1. Questionnaire: "Given two strings, are they anagrams?" → solve with a dict counter (reuse Two Sum's dict logic).
2. Frequency map / counter pattern (`.get(word,0)+1` reunited with DSA).
3. Time complexity in interview words: "O(n) with dict, O(n) without sort; sorted two-pointer O(n) time, O(1) space."
4. Rotate an array in one line (comprehension reuse).

**Practice to keep warm:** write the two_sum_indices function from memory (no notes) once a day — 3 minutes.

---

## 6. Key takeaways from this session

1. Two Sum = dict + "who completes me". One pass, O(n).
2. Two-pointer = three rules: too small → L right, too big → R left, equal → win.
3. Sorting is what makes two-pointer safe — it gives the "known effect" guarantee.
4. When stuck: drop to fingers, tiny steps, verify every single move before continuing.
5. "I don't understand" → ask. Better than faking it.

---

## 7. Fixed answer templates for interviews

**"Solve Two Sum"** → dict, "who completes me", O(n) time O(n) space.
**"Can you do it with no extra memory?"** → Two-pointer only if already sorted, else sort first (O(n log n)).
**"Why does two-pointer need sorted?"** → guarantee that every move changes the sum in a known direction; without it you'd scan all pairs.