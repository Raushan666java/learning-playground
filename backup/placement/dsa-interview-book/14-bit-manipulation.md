## Chapter 13: Bit Manipulation

### 13.1 Theory

Bit manipulation uses individual bits of integers to solve problems efficiently. The core operators are:

| Operator | Symbol | Example (5 & 3) | Description |
|---|---|---|---|
| AND | `&` | `0101 & 0011 = 0001` | Both bits must be 1 |
| OR | `|` | `0101 | 0011 = 0111` | At least one bit is 1 |
| XOR | `^` | `0101 ^ 0011 = 0110` | Bits differ |
| NOT | `~` | `~0101 = ...1010` | Flips all bits (two's complement) |
| Left shift | `<<` | `0001 << 2 = 0100` | Multiply by 2^n |
| Right shift | `>>` | `0100 >> 2 = 0001` | Divide by 2^n (floor) |

**Essential bit tricks:**

1. **`n & (n - 1)`** — removes the lowest set bit. This is THE most useful bit trick. It turns off the rightmost 1-bit.
   - Example: `12 (1100) & 11 (1011) = 8 (1000)`
   - Use: count set bits, check power of 2, iterate over subsets of set bits.

2. **XOR properties:**
   - `a ^ a = 0` (self-canceling)
   - `a ^ 0 = a` (identity)
   - `a ^ b = b ^ a` (commutative)
   - `(a ^ b) ^ c = a ^ (b ^ c)` (associative)
   - Use: find unique element (XOR all, duplicates cancel), swap without temp variable.

3. **Shifting:**
   - `n << k` = n * 2^k (left shift multiplies by 2)
   - `n >> k` = floor(n / 2^k) (right shift divides by 2)
   - Use: isolate specific bit `(n >> k) & 1`, build masks `1 << k`.

4. **Bit masks:**
   - `1 << n` creates a mask with bit n set.
   - Check if bit k is set: `(n >> k) & 1 == 1`
   - Set bit k: `n | (1 << k)`
   - Clear bit k: `n & ~(1 << k)`
   - Toggle bit k: `n ^ (1 << k)`

5. **Iterating over subsets:**
   - For a bitmask `mask`, iterate over all subsets: `submask = mask; while submask: submask = (submask - 1) & mask`
   - This gives all 2^k subsets of k set bits.

**Python-specific note:** Python integers have arbitrary precision (no fixed bit width). `~0` in Python is `-1`, not all 1s in a 32-bit sense. For problems that assume 32-bit integers, use `& 0xFFFFFFFF` to mask to 32 bits.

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
Time O(n), Space O(1). **Pattern:** XOR all numbers together. Duplicates cancel (a ^ a = 0), leaving only the unique number. This works because XOR is commutative and associative.

---

**Problem 191: Single Number II (every other appears three times)**
```python
def single_number_ii(nums):
    ones = 0
    twos = 0
    for n in nums:
        ones = (ones ^ n) & ~twos
        twos = (twos ^ n) & ~ones
    return ones
```
Time O(n), Space O(1). **Pattern:** use two bitmasks — `ones` tracks bits that have appeared once mod 3, `twos` tracks bits that have appeared twice mod 3. After processing all numbers, `ones` contains the bits of the unique number. This is a finite automaton for each bit position.

---

**Problem 192: Single Number III (two unique numbers)**
```python
def single_number_iii(nums):
    xor_all = 0
    for n in nums:
        xor_all ^= n
    # xor_all = a ^ b where a and b are the two unique numbers
    # Find the rightmost set bit (where a and b differ)
    diff_bit = xor_all & (-xor_all)
    a = 0
    for n in nums:
        if n & diff_bit:
            a ^= n
    b = xor_all ^ a
    return [a, b]
```
Time O(n), Space O(1). **Pattern:** XOR all numbers gives a ^ b. The rightmost set bit of a ^ b is a position where a and b differ. Use this bit to partition all numbers into two groups — XOR each group separately to isolate a and b.

---

**Problem 193: Number of 1 Bits**
```python
def hamming_weight(n):
    count = 0
    while n:
        n &= (n - 1)
        count += 1
    return count
```
Time O(set bits), Space O(1). **Pattern:** `n & (n - 1)` removes the lowest set bit each iteration. Loop runs exactly as many times as there are 1-bits — faster than checking all 32 bits.

---

**Problem 194: Reverse Bits**
```python
def reverse_bits(n):
    result = 0
    for _ in range(32):
        result = (result << 1) | (n & 1)
        n >>= 1
    return result
```
Time O(1) (32 iterations), Space O(1). **Pattern:** shift result left, shift n right, OR the lowest bit of n into result. This reverses bit-by-bit from LSB to MSB.

---

**Problem 195: Sum of Two Integers Without + or -**
```python
def get_sum(a, b):
    mask = 0xFFFFFFFF
    while b != 0:
        a, b = (a ^ b) & mask, ((a & b) << 1) & mask
    return a if a <= 0x7FFFFFFF else ~(a ^ mask)
```
Time O(1) (bounded by integer width), Space O(1). **Pattern:** XOR gives sum-without-carry, AND+shift gives the carry; repeat until no carry remains. The mask handles Python's arbitrary-precision integers to simulate 32-bit behavior.

---

**Problem 196: Missing Number**
```python
def missing_number(nums):
    result = len(nums)
    for i, n in enumerate(nums):
        result ^= i ^ n
    return result
```
Time O(n), Space O(1). **Pattern:** XOR all indices (0 to n) with all values. Every number that appears in both cancels out. The remaining value is the missing number. Initialize result with `len(nums)` since that index is never in the array.

---

**Problem 197: Power of Two**
```python
def is_power_of_two(n):
    return n > 0 and (n & (n - 1)) == 0
```
Time O(1), Space O(1). **Pattern:** powers of two have exactly one set bit in binary. `n & (n - 1)` removes the lowest set bit — if the result is 0, there was exactly one bit set. Must also check n > 0 (0 and negative numbers are not powers of two).

---

**Problem 198: Counting Bits (DP + bit manipulation)**
```python
def count_bits(n):
    dp = [0] * (n + 1)
    for i in range(1, n + 1):
        dp[i] = dp[i >> 1] + (i & 1)
    return dp
```
Time O(n), Space O(n). **Pattern:** dp[i] = dp[i >> 1] + (i & 1). Right-shifting i gives i/2, which has all the same bits except the lowest. The lowest bit of i is `i & 1`. This builds on smaller subproblems — a DP approach using bit manipulation.

---

**Problem 199: Bitwise AND of Numbers Range**
```python
def range_bitwise_and(left, right):
    shift = 0
    while left != right:
        left >>= 1
        right >>= 1
        shift += 1
    return left << shift
```
Time O(log n), Space O(1). **Pattern:** the AND of a range is determined by the common prefix of left and right in binary. Shift both right until they're equal — the remaining bits shifted back give the answer. All bits that differ between left and right will be 0 in the result.

### 13.3 Quick-Fire List
200. UTF-8 Validation — check byte patterns: 1-byte (0xxxxxxx), 2-byte (110xxxxx 10xxxxxx), etc.
201. Bitwise AND of Two Binary Strings — convert to int, AND, convert back
202. Find the Difference — XOR all chars of s and t together
203. Binary Number with Alternating Bits — XOR n with n>>1, check if result is all 1s
204. Convert Binary Number in Linked List to Integer — accumulate: result = result*2 + node.val
205. AND of Integers in Range — find common prefix of left and right (same as Problem 199)
206. Minimum Flips to Make a OR b Equal to c — count differing bits in a|b vs c
207. Encode and Decode Strings — length-prefix encoding with bit manipulation for the length field

---

**Problem 200: Single Number III (full explanation)**
The pattern here is elegant: XOR all numbers gives `a ^ b` where a and b are the two unique numbers. Since a != b, `a ^ b` has at least one set bit. The rightmost set bit (`diff_bit = xor_all & (-xor_all)`) marks a position where a and b differ. Partition all numbers into two groups based on this bit — XOR each group separately to isolate a and b.

**Problem 201: UTF-8 Validation**
```python
def valid_utf8(data):
    num_bytes = 0
    for byte in data:
        if num_bytes == 0:
            if (byte >> 5) == 0b110:
                num_bytes = 1
            elif (byte >> 4) == 0b1110:
                num_bytes = 2
            elif (byte >> 3) == 0b11110:
                num_bytes = 3
            elif (byte >> 7) == 0:
                continue
            else:
                return False
        else:
            if (byte >> 6) != 0b10:
                return False
            num_bytes -= 1
    return num_bytes == 0
```
Time O(n), Space O(1). **Pattern:** UTF-8 uses leading 1-bits to indicate multi-byte sequences: 110xxxxx (2 bytes), 1110xxxx (3 bytes), 11110xxx (4 bytes). Continuation bytes start with 10. Track the expected number of continuation bytes and validate each one.

---

**Problem 202: Find the Difference**
```python
def find_the_difference(s, t):
    result = 0
    for ch in s + t:
        result ^= ord(ch)
    return chr(result)
```
Time O(n), Space O(1). **Pattern:** XOR all characters in s and t. Every character in s cancels with its copy in t. The remaining value is the added character. This works because XOR is commutative and associative.

---

**Problem 203: Binary Number with Alternating Bits**
```python
def has_alternating_bits(n):
    xor = n ^ (n >> 1)
    return xor & (xor + 1) == 0
```
Time O(1), Space O(1). **Pattern:** if n has alternating bits, then `n ^ (n >> 1)` produces a number with all 1s (e.g., 5=101, 5>>1=010, XOR=111). A number with all 1s satisfies `x & (x+1) == 0` (x+1 carries through all bits to produce a single 1 followed by zeros).

---

**Problem 204: Minimum Flips to Make a OR b Equal to c**
```python
def min_flips(a, b, c):
    flips = 0
    while a > 0 or b > 0 or c > 0:
        bit_a, bit_b, bit_c = a & 1, b & 1, c & 1
        if bit_c == 0:
            flips += bit_a + bit_b
        else:
            flips += 1 if (bit_a == 0 and bit_b == 0) else 0
        a >>= 1
        b >>= 1
        c >>= 1
    return flips
```
Time O(1) (32 iterations max), Space O(1). **Pattern:** check each bit position independently. If c's bit is 1, we need at least one of a or b's bit to be 1 (flip both if both are 0). If c's bit is 0, both a and b's bits must be 0 (flip each 1).

---

### 13.4 Edge Cases

- **n = 0:** `hamming_weight(0)` = 0, `is_power_of_two(0)` = False. `missing_number([1,2,3])` with len=3 should return 0.
- **Negative numbers in Python:** Python uses arbitrary-precision integers. `~0` = `-1`, not `0xFFFFFFFF`. For 32-bit problems, mask with `& 0xFFFFFFFF`.
- **Overflow simulation:** Python doesn't overflow like C/Java. When a problem specifies 32-bit integers, manually mask to 32 bits: `a & 0xFFFFFFFF`.
- **Single bit operations:** `n & (n-1)` on n=0 returns 0 (no set bits to remove). `n ^ n` = 0 (always).
- **Reversing 0:** `reverse_bits(0)` should return 0. The loop handles this correctly.
- **MAX_INT + 1:** In languages with fixed-width integers, this wraps to MIN_INT. In Python, it doesn't — but interview problems may assume it does.
- **Left shift by 32 or more:** in Python, `1 << 32` is valid and gives 4294967296. In C/Java, shifting by >= bit width is undefined behavior.
- **XOR with self:** `n ^ n` = 0. This is the foundation of the Single Number problem. Never forget this property.

### 13.5 Common Mistakes

1. **Python's arbitrary-precision integers.** `~0` in Python is `-1`, not `0xFFFFFFFF`. For problems that assume 32-bit behavior (Sum of Two Integers), mask with `& 0xFFFFFFFF` after every operation.
2. **Forgetting n > 0 check in Power of Two.** `(0 & -1) == 0` is True, but 0 is not a power of two. Always check `n > 0`.
3. **Confusing << and >> direction.** `<<` shifts left (multiplies), `>>` shifts right (divides). A common error is reversing these.
4. **Not handling the carry propagation in Sum of Two Integers.** The carry `((a & b) << 1)` must be masked to 32 bits. Without masking, Python's arbitrary precision causes an infinite loop.
5. **XORing with wrong initial value in Missing Number.** Initialize result with `len(nums)` (the missing index), not 0. XORing with 0 doesn't contribute the missing index.
6. **Bitwise AND of Range: not finding the common prefix.** The naive O(n) approach (AND every number) is too slow for large ranges. The O(log n) shift-based approach is the correct one.
7. **Counting Bits: wrong recurrence.** `dp[i] = dp[i >> 1] + (i & 1)` is correct. `dp[i] = dp[i-1] + (i & 1)` is wrong — i and i-1 may have completely different bit counts.
8. **Not using `& 1` to extract the lowest bit.** `n & 1` gives the lowest bit (0 or 1). Some people mistakenly use `n % 2` — this works but is less idiomatic for bit manipulation contexts.

### 13.6 Bit Manipulation Patterns Summary

| Pattern | Key Trick | Example Problems |
|---|---|---|
| Find unique element | XOR all elements | Single Number I, II, III |
| Count set bits | `n & (n-1)` removes lowest bit | Number of 1 Bits, Counting Bits |
| Check power of 2 | `n > 0 and (n & (n-1)) == 0` | Power of Two |
| Isolate lowest bit | `n & (-n)` | Find Difference, Binary Alternating |
| Build mask | `1 << k` for kth bit | Set/Clear/Toggle specific bits |
| Shift and accumulate | `result = result << 1 | bit` | Reverse Bits, Binary to Integer |
| Common prefix | Shift right until equal | Bitwise AND of Range |
| Simulate arithmetic | XOR = sum, AND+shift = carry | Sum Without +/- |

**When to reach for bit manipulation:**
1. The problem involves binary representations explicitly.
2. You need O(1) space for counting/matching.
3. XOR properties could cancel duplicates.
4. The problem mentions "bits," "binary," or "parity."
5. You need to iterate over subsets of a set (bitmask DP).

### 13.7 Bit Masking for Subsets

A powerful technique: represent a subset as a bitmask where bit i is 1 if element i is included.

```python
def all_subsets(nums):
    n = len(nums)
    result = []
    for mask in range(1 << n):  # 2^n subsets
        subset = []
        for i in range(n):
            if mask & (1 << i):
                subset.append(nums[i])
        result.append(subset)
    return result
```

```python
def all_subsets_of_size_k(nums, k):
    n = len(nums)
    result = []
    for mask in range(1 << n):
        if bin(mask).count('1') == k:
            subset = [nums[i] for i in range(n) if mask & (1 << i)]
            result.append(subset)
    return result
```

**Iterating over subsets of a set:**
```python
def subsets_of_mask(mask):
    """Iterate over all non-empty subsets of mask."""
    submask = mask
    while submask:
        # process submask
        submask = (submask - 1) & mask
```

This gives all 2^k subsets of k set bits in O(2^k) time — used in bitmask DP for problems like "Partition to K Equal Sum Subsets."

### 13.8 Python-Specific Bit Tricks

**Two's complement in Python:**
```python
# -n in two's complement is ~n + 1, or equivalently:
def negate(n):
    return ~n + 1

# Python's negative numbers use infinite-precision two's complement
# -1 in binary is ...111111 (infinite 1s to the left)
```

**Bit counting without loops:**
```python
# Python 3.10+ has int.bit_count()
n = 0b101101
print(n.bit_count())  # 4

# For older Python versions:
def popcount(n):
    count = 0
    while n:
        n &= n - 1
        count += 1
    return count
```

**Bit-length of a number:**
```python
n = 42
print(n.bit_length())  # 6 (number of bits needed to represent n)
```

**Converting to binary and back:**
```python
bin(42)      # '0b101010'
int('101010', 2)  # 42
format(42, '08b')  # '00101010' (8-bit zero-padded)
```

### 13.9 Bit Manipulation Interview Cheat Sheet

Quick reference for common bit operations:

| Operation | Codes | Complexity |
|---|---|---|
| Count set bits | `n & (n-1)` loop; `n.bit_count()` Py3.10+ | O(popcount) / O(1) |
| Lowest set bit | `n & (-n)` | O(1) |
| Check bit k | `(n >> k) & 1` | O(1) |
| Set bit k | `n | (1 << k)` | O(1) |
| Clear bit k | `n & ~(1 << k)` | O(1) |
| Toggle bit k | `n ^ (1 << k)` | O(1) |
| Power of 2 | `n > 0 and (n & (n-1)) == 0` | O(1) |
| Reverse bits | shift + OR loop | O(bit width) |
| Sum without + | XOR + carry loop | O(bit width) |
| Common prefix (AND range) | shift until equal | O(log n) |
| Xor all (find unique) | loop with `^=` | O(n) |

**Pro-tips:**
- State the exact bit width when relevant: "32-bit integers" or "n-bit."
- Use `bin(n)` and `format(n, 'b')` to debug bit operations during interviews.
- Use `int.bit_count()` confidently if using Python 3.10+ — it's O(1) in C.
- For negative numbers, always confirm whether the problem means signed or unsigned.

### 13.6 Mock Interview Tips

- **State the bit trick before coding.** "I'll use `n & (n-1)` to remove the lowest set bit, which counts set bits in O(popcount) time." This shows mastery of the core trick.
- **Show the binary representation.** For XOR problems, write the numbers in binary and show how duplicates cancel. This makes the solution intuitive.
- **Mention complexity early.** "This is O(n) time and O(1) space since I'm using constant extra variables regardless of input size."
- **For follow-ups,** be ready to adapt: "What if the array has three unique numbers?" shifts you to the Single Number II solution. "What if we need the AND of all numbers in a range?" shifts you to the common-prefix approach.
- **Explain WHY bit tricks work.** "XOR is commutative and associative, so a ^ b ^ a = (a ^ a) ^ b = 0 ^ b = b." This proves you understand the math, not just the pattern.
- **Connect to real applications.** "Bit manipulation is used in networking (subnet masks), graphics (pixel operations), and cryptography (XOR ciphers)." This shows breadth of knowledge.
