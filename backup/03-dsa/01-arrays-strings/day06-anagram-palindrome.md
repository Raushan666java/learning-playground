# Day 6 — Anagram + Palindrome Problems

---

## Learning Objectives
- Master Anagram problems
- Master Palindrome problems
- Practice with 5 problems

---

## Part 1: Anagram Patterns (1 hour)

### What is an Anagram?
```
Two strings are anagrams if they contain same characters
in same frequency.

"listen" ↔ "silent"
"earth" ↔ "heart"
```

### Anagram Patterns
```
1. Check if two strings are anagrams
2. Group anagrams together
3. Find all anagrams in a string
4. Check if one string is anagram of another
```

---

## Part 2: Problem Solving (3 hours)

### Problem 1: Group Anagrams
```
Group strings that are anagrams.

Input: strs = ["eat","tea","tan","ate","nat","bat"]
Output: [["bat"],["nat","tan"],["ate","eat","tea"]]
```

**Solution O(n * k log k)**
```python
from collections import defaultdict

def group_anagrams(strs):
    anagram_map = defaultdict(list)
    
    for s in strs:
        sorted_s = ''.join(sorted(s))
        anagram_map[sorted_s].append(s)
    
    return list(anagram_map.values())

# Test
print(group_anagrams(["eat","tea","tan","ate","nat","bat"]))
# [["bat"],["nat","tan"],["ate","eat","tea"]]
```

### Problem 2: Find All Anagrams in a String
```
Find all start indices of p's anagrams in s.

Input: s = "cbaebabacd", p = "abc"
Output: [0, 6]
```

**Solution O(n)**
```python
from collections import Counter

def find_anagrams(s, p):
    if len(s) < len(p):
        return []
    
    p_count = Counter(p)
    s_count = Counter()
    result = []
    
    for i in range(len(s)):
        s_count[s[i]] += 1
        
        if i >= len(p):
            left_char = s[i - len(p)]
            s_count[left_char] -= 1
            if s_count[left_char] == 0:
                del s_count[left_char]
        
        if s_count == p_count:
            result.append(i - len(p) + 1)
    
    return result

# Test
print(find_anagrams("cbaebabacd", "abc"))  # [0, 6]
```

### Problem 3: Palindrome Problems - Valid Palindrome II
```
Check if string can be palindrome by deleting at most one character.

Input: s = "aba"
Output: true
```

**Solution O(n)**
```python
def valid_palindrome_ii(s):
    def is_palindrome(left, right):
        while left < right:
            if s[left] != s[right]:
                return False
            left += 1
            right -= 1
        return True
    
    left, right = 0, len(s) - 1
    
    while left < right:
        if s[left] != s[right]:
            return is_palindrome(left + 1, right) or is_palindrome(left, right - 1)
        left += 1
        right -= 1
    
    return True

# Test
print(valid_palindrome_ii("aba"))      # True
print(valid_palindrome_ii("abca"))     # True
print(valid_palindrome_ii("abc"))      # False
```

### Problem 4: Longest Palindromic Substring
```
Find longest palindromic substring.

Input: s = "babad"
Output: "bab" or "aba"
```

**Solution O(n²)**
```python
def longest_palindrome(s):
    def expand_around_center(left, right):
        while left >= 0 and right < len(s) and s[left] == s[right]:
            left -= 1
            right += 1
        return s[left + 1:right]
    
    longest = ""
    
    for i in range(len(s)):
        odd = expand_around_center(i, i)
        even = expand_around_center(i, i + 1)
        
        if len(odd) > len(longest):
            longest = odd
        if len(even) > len(longest):
            longest = even
    
    return longest

# Test
print(longest_palindrome("babad"))  # "bab"
print(longest_palindrome("cbbd"))   # "bb"
```

### Problem 5: Palindrome Number
```
Check if integer is palindrome.

Input: x = 121
Output: true
```

**Solution O(log n)**
```python
def is_palindrome_number(x):
    if x < 0:
        return False
    
    original = x
    reversed_num = 0
    
    while x > 0:
        reversed_num = reversed_num * 10 + x % 10
        x //= 10
    
    return original == reversed_num

# Test
print(is_palindrome_number(121))   # True
print(is_palindrome_number(-121))  # False
print(is_palindrome_number(10))    # False
```

### Problem 6: Palindromic Substrings (Count)
```
Count how many substrings are palindromes.

Input: s = "abc"
Output: 3 ("a","b","c")
```

**Solution O(n²)**
```python
def count_substrings(s):
    count = 0
    
    def expand(left, right):
        nonlocal count
        while left >= 0 and right < len(s) and s[left] == s[right]:
            count += 1
            left -= 1
            right += 1
    
    for i in range(len(s)):
        expand(i, i)      # odd length
        expand(i, i + 1)  # even length
    
    return count

print(count_substrings("abc"))   # 3
print(count_substrings("aaa"))   # 6
```

### Problem 7: Longest Palindrome by Concatenating Two Letter Words
```
Max length palindrome from pairs of 2-letter words.

Input: words = ["lc","cl","gg"]
Output: 6 (lc + gg + cl)
```

**Solution O(n)**
```python
from collections import Counter

def longest_palindrome(words):
    count = Counter(words)
    answer = 0
    central = False
    
    for word, c in count.items():
        if word[0] == word[1]:
            if c % 2 == 1:
                central = True
            answer += (c // 2) * 2 * 2
        else:
            reverse = word[::-1]
            if reverse in count:
                answer += min(c, count[reverse]) * 2
    
    if central:
        answer += 2
    
    return answer

print(longest_palindrome(["lc","cl","gg"]))  # 6
```

### Problem 8: Minimum Number of Moves to Make Palindrome
```
Return min moves to make string palindrome (adjacent swaps).

Input: s = "aabb"
Output: 2
```

**Solution O(n²)**
```python
def min_moves_to_make_palindrome(s):
    s = list(s)
    moves = 0
    left, right = 0, len(s) - 1
    
    while left < right:
        if s[left] == s[right]:
            left += 1
            right -= 1
            continue
        
        k = right
        while k > left and s[k] != s[left]:
            k -= 1
        
        if k == left:  # left is unpaired, swap with next
            s[left], s[left + 1] = s[left + 1], s[left]
            moves += 1
        else:
            while k < right:
                s[k], s[k + 1] = s[k + 1], s[k]
                moves += 1
                k += 1
            left += 1
            right -= 1
    
    return moves

print(min_moves_to_make_palindrome("aabb"))  # 2
```

### Problem 9: Anagram with Permutation Check (Palindrome Permutation)
```
Check if string can be rearranged into a palindrome.

Input: s = "code"
Output: False
Input: s = "aab"
Output: True ("aba")
```

**Solution O(n)**
```python
from collections import Counter

def can_permute_palindrome(s):
    count = Counter(s)
    odd_count = sum(1 for v in count.values() if v % 2 == 1)
    return odd_count <= 1

print(can_permute_palindrome("code"))  # False
print(can_permute_palindrome("aab"))   # True
```

### Problem 10: Longest Palindrome Subsequence (Bonus - DP)
```
Longest palindromic subsequence length.

Input: s = "bbbab"
Output: 4 ("bbbb")
```

**Solution O(n²) DP**
```python
def longest_palindrome_subseq(s):
    n = len(s)
    dp = [[0] * n for _ in range(n)]
    
    for i in range(n - 1, -1, -1):
        dp[i][i] = 1
        for j in range(i + 1, n):
            if s[i] == s[j]:
                dp[i][j] = dp[i + 1][j - 1] + 2
            else:
                dp[i][j] = max(dp[i + 1][j], dp[i][j - 1])
    
    return dp[0][n - 1]

print(longest_palindrome_subseq("bbbab"))  # 4
```

---

## Part 3: Common Mistakes to Avoid

```python
# ❌ Mistake 1: Sorting as the only approach
# Sorting is O(n log n); use Counter for O(n) when needed

# ❌ Mistake 2: Not clearing counter keys at 0 in sliding window
if s_count[left_char] == 0:
    del s_count[left_char]  # Needed for Counter equality

# ❌ Mistake 3: Palindrome checks with case/punctuation
# Always normalize: use .lower() and .isalnum() filters

# ❌ Mistake 4: Only checking odd-length centers
# Palindromes can be even length ("bb") - must check both i,i and i,i+1

# ❌ Mistake 5: Forgetting negative numbers aren't palindromes
if x < 0:
    return False

# ❌ Mistake 6: Palindrome permutation ≠ palindrome itself
# Palindrome permutation just needs at most one odd-frequency char
```

---

## Part 4: Anagram vs Palindrome Cheat Sheet

```
ANAGRAM:
- Same chars, same frequency
- Use Counter / sorted string as key
- Group via hash map
- Sliding window for finding in string

PALINDROME:
- Reads same forward/backward
- Two-pointer check O(n)
- Expand around center for substrings O(n²)
- DP for subsequence O(n²)
- Number reverse for integer
```

---

## Part 5: Interview Questions (30 minutes)

### Q1: How to check if two strings are anagrams?
**Answer:** Sort both and compare (O(n log n)), or use hash map/Counter (O(n)).

### Q2: How to group anagrams efficiently?
**Answer:** Use sorted string (or tuple of char counts) as hash key.

### Q3: Time complexity of palindrome check?
**Answer:** O(n) with two pointers from both ends.

### Q4: How to find longest palindromic substring?
**Answer:** Expand around each center (O(n²)). Manacher's algorithm is O(n) for very long strings.

### Q5: Can a number be a palindrome?
**Answer:** Yes, reverse the integer and compare (avoid overflow by reversing halfway).

### Q6: How to count palindromic substrings?
**Answer:** Expand around every center (odd + even) counting matches — O(n²).

### Q7: What's the difference between substring and subsequence palindrome?
**Answer:** Substring is contiguous (expand-around-center, O(n²)); subsequence can skip chars (DP, O(n²)).

### Q8: How to check if a string can form a palindrome?
**Answer:** Count char frequencies — palindrome possible if at most one char has odd count.

### Q9: Space-optimized anagram check for lowercase?
**Answer:** Use a 26-element array, increment for s, decrement for t, check all zeros.

### Q10: What's Manacher's algorithm?
**Answer:** Finds longest palindromic substring in O(n) using symmetry properties, but complex to implement.

---

## Part 6: 20+ Practice Problems

```
Anagram Problems:
1. Valid anagram (LC 242)
2. Group anagrams (LC 49)
3. Find all anagrams in string (LC 438)
4. Minimum window substring (LC 76)
5. Anagram grouping with sorted key
6. Count anagram substrings (GFG)
7. Longest anagram substring

Palindrome Problems:
8. Valid palindrome (LC 125)
9. Valid palindrome II (LC 680)
10. Palindrome number (LC 9)
11. Longest palindromic substring (LC 5)
12. Palindromic substrings (LC 647)
13. Palindrome linked list (LC 234)
14. Palindrome partitioning (LC 131)
15. Palindrome permutation (LC 266)
16. Longest palindromic subsequence (LC 516)
17. Shortest palindrome (LC 214)
18. Break a palindrome (LC 1328)
19. Longest palindrome by concat two-letter words (LC 2131)
20. Minimum moves to make palindrome (LC 2193)
```

---

## Part 7: Daily Practice (30 minutes)

### Today's Problems
```
1. Group Anagrams (Medium) ✅
2. Find All Anagrams (Medium) ✅
3. Valid Palindrome II (Easy) ✅
4. Longest Palindromic Substring (Medium) ✅
5. Palindrome Number (Easy) ✅
6. Palindromic Substrings Count (Medium) ✅
7. Longest Palindrome by Concatenating Words (Medium) ✅
8. Min Moves to Make Palindrome (Hard) ✅
9. Palindrome Permutation (Easy) ✅
10. Longest Palindromic Subsequence (Medium) ✅
```

### Tomorrow's Preview
```
Day 7: Week 1 Review
- Review all problems
- Solve 5 mixed problems
- Mock interview
```

---

## Summary

```
Today's Topics:
- Anagram patterns
- Palindrome patterns
- 10 problems solved
- Common mistakes and templates

Key Takeaways:
- Use hash map for anagram grouping
- Use two pointers for palindrome check
- Expand around center for palindrome substring
- Palindrome permutation: at most one odd count
- Counter sliding window for anagrams in string
```
