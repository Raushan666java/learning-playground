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

---

## Part 3: Interview Questions (30 minutes)

### Q1: How to check if two strings are anagrams?
**Answer:** Sort both and compare, or use hash map to count characters.

### Q2: How to group anagrams efficiently?
**Answer:** Use sorted string as key in hash map.

### Q3: What is the time complexity of palindrome check?
**Answer:** O(n) - Two pointers from both ends.

### Q4: How to find longest palindromic substring?
**Answer:** Expand around each center (O(n²)).

### Q5: Can a number be a palindrome?
**Answer:** Yes, reverse the number and compare with original.

---

## Part 4: Daily Practice (30 minutes)

### Today's Problems
```
1. Group Anagrams (Medium) ✅
2. Find All Anagrams (Medium) ✅
3. Valid Palindrome II (Easy) ✅
4. Longest Palindromic Substring (Medium) ✅
5. Palindrome Number (Easy) ✅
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
- 5 problems solved

Key Takeaways:
- Use hash map for anagram grouping
- Use two pointers for palindrome check
- Expand around center for palindrome substring
```
