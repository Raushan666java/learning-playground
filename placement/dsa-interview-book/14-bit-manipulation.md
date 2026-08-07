## Chapter 13: Bit Manipulation

### 13.1 Theory
Core operators: `&` `|` `^` `~` `<<` `>>`. The single most useful trick: `n & (n-1)` removes the lowest set bit (used for counting bits, checking power-of-2). XOR's self-cancelling property (`a^a=0`, `a^0=a`) solves "find the unique/missing number" problems in O(1) space.

**Company signal:** Usually a quick Easy-tier warm-up question, occasionally embedded inside a harder problem (Maximum XOR uses a bit-trie).

### 13.2 Full Solutions

**Problem 190: Single Number**
```python
def single_number(nums):
    result = 0
    for n in nums:
        result ^= n
    return result
```
Time O(n), Space O(1).

---

**Problem 191: Number of 1 Bits**
```python
def hamming_weight(n):
    count = 0
    while n:
        n &= (n - 1)
        count += 1
    return count
```
Time O(set bits), Space O(1).

---

**Problem 192: Sum of Two Integers Without + or -**
```python
def get_sum(a, b):
    mask = 0xFFFFFFFF
    while b != 0:
        a, b = (a ^ b) & mask, ((a & b) << 1) & mask
    return a if a <= 0x7FFFFFFF else ~(a ^ mask)
```
Time O(1) (bounded by integer width), Space O(1). **Pattern:** XOR gives sum-without-carry, AND+shift gives the carry; repeat until no carry remains.

### 13.3 Quick-Fire List
193. Counting Bits — dp(i) = dp(i >> 1) + (i & 1), building on smaller subproblems
194. Missing Number — XOR all indices and values together, or use sum formula n(n+1)/2 - sum(nums)
195. Reverse Bits — shift and build result bit by bit
196. Power of Two — n > 0 and (n & (n-1)) == 0

---
