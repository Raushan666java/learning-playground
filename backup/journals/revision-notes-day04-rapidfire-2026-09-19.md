# Revision Notes — Day 04: Rapid-Fire Full Revision

**Date:** 2026-09-19
**Session:** Quick-fire revision of ALL concepts from Days 1–4 (operators → DSA)
**Circumstances:** user wanted fast practice; scored every round live.

---

## ROUND 1 — Operators (5/5 ✅)

```
1. 17 % 5  = 2     remainder
2. 17 // 5 = 3     floor division
3. 2 + 3 * 4 = 14  precedence: multiply before + (NOT 20)
4. 10 - 4 + 2 = 8  left→right on equal level (NOT 4)
5. 2 ** 3 = 8      power
```

## ROUND 2 — Comprehensions & range (2/4, 2 slips fixed)

```
1. range(4, 8)         → 4 5 6 7     (stop excluded)    ✅
2. [n * 2 for n in range(4)]  → [0, 2, 4, 6]
   range(4) = 0,1,2,3 — starts at 0, n*2 doubles.
   user said "not understand" → range starts at 0, NOT 1
3. range(1, 10, 2)     → 1 3 5 7 9   (ODD, start=1)
   user said 246810 — that's range(2,10,2). START = pattern.
4. [n for n in [3,8,5,2] if n > 4]  → [8, 5]             ✅
```

**Rule:** `range(n)` starts at **0**, never includes n. The **start number** sets the pattern.

## ROUND 3 — Dicts & slicing (3/4)

```
1. d.name on {"name":"Amit"} → ERROR (no dot-access on dicts)   ✅
2. d.get("missing")          → None (not "missing")             ❌ vocab
3. "racecar"[::-1]           → "racecar" (whole word reversed)  ✅
4. "hello"[::-1]             → "olleh"                          ✅
```

**The confusion that appeared and died:**
```
s[-1]     → last char only      "racecar"[-1]="r"  "hello"[-1]="o"
s[::-1]   → whole string reversed
```
**Hook:** `[::-1]` = three bracket chars → whole word backwards. `[-1]` = two → just last letter.

## ROUND 4 — Big concept recall (3/6, slips re-anchored)

```
1. Two Sum storage    → dict (seen = {}) — "who completes me"
2. Two-Pointer needs  → sorted array                 ✅
3. Sliding window max on [4,1,9,3], k=2 → 12, [9,3]  ✅  (Q11 logged)
4. elif rule          → runs only if if fails        ✅
5. continue           → skip current iteration only  ✅
6. binary search 8 items → 4 checks (8→4→2→1)        slip → anchored
```

**Anchors (one word each):**
- Two Sum = **dict**
- Kadane reset = **negative**
- binary search log = **halvings** (8 items→4, 16 items→5, 1M→~20)

## Kadane re-trace (Q12, logged correct)

```
arr = [3, -2, 5]
 3 → max(3, 0+3) = 3
-2 → max(-2, 3-2) = 1
 5 → max(5, 1+5) = 6
best = 6 ✅   (whole array)
```

---

# PROGRESS SNAPSHOT
```
Subjects: 3 | Lessons: 11 | Skills mastered: 12
Questions: 13 | Answers logged: 12
Open: Q13 — hard Kadane [-2,1,-3,4,-1,2,1,-5,4] = 6, subarray [4,-1,2,1]
```