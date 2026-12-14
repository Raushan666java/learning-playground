# Day 5 — Strings Basics

---

## Learning Objectives
- Master String operations
- Learn common string problems
- Practice with 5 problems

---

## Part 1: String Fundamentals (1 hour)

### What is a String?
```
String: Sequence of characters

s = "Hello World"
Index: 0 1 2 3 4 5 6 7 8 9 10

Access: O(1)
Search: O(n)
Concatenation: O(n)
```

### String Operations
```python
# Create
s = "Hello World"

# Access
print(s[0])      # H
print(s[-1])     # d

# Slice
print(s[0:5])    # Hello
print(s[6:])     # World

# Methods
print(s.upper())        # HELLO WORLD
print(s.lower())        # hello world
print(s.replace("World", "Python"))  # Hello Python
print(s.split())        # ['Hello', 'World']
print(s.find("World"))  # 6
print(s.count("l"))     # 3

# String is immutable
# s[0] = "h"  # ❌ TypeError
```

### String as Array
```python
# Convert to list for modification
s = "Hello"
s_list = list(s)
s_list[0] = "h"
s = "".join(s_list)
print(s)  # hello
```

---

## Part 2: Problem Solving (3 hours)

### Problem 1: Reverse String
```
Reverse string in-place.

Input: s = ["h","e","l","l","o"]
Output: ["o","l","l","e","h"]
```

**Solution O(n)**
```python
def reverse_string(s):
    left = 0
    right = len(s) - 1
    
    while left < right:
        s[left], s[right] = s[right], s[left]
        left += 1
        right -= 1
    
    return s

# Test
print(reverse_string(["h","e","l","l","o"]))  # ["o","l","l","e","h"]
```

### Problem 2: Valid Palindrome
```
Check if string is palindrome (alphanumeric only).

Input: s = "A man, a plan, a canal: Panama"
Output: true
```

**Solution O(n)**
```python
def is_palindrome(s):
    left = 0
    right = len(s) - 1
    
    while left < right:
        while left < right and not s[left].isalnum():
            left += 1
        while left < right and not s[right].isalnum():
            right -= 1
        
        if s[left].lower() != s[right].lower():
            return False
        
        left += 1
        right -= 1
    
    return True

# Test
print(is_palindrome("A man, a plan, a canal: Panama"))  # True
print(is_palindrome("race a car"))  # False
```

### Problem 3: Valid Anagram
```
Check if two strings are anagrams.

Input: s = "anagram", t = "nagaram"
Output: true
```

**Solution 1: Sorting O(n log n)**
```python
def is_anagram(s, t):
    return sorted(s) == sorted(t)
```

**Solution 2: Hash Map O(n)**
```python
def is_anagram(s, t):
    if len(s) != len(t):
        return False
    
    count = {}
    
    for char in s:
        count[char] = count.get(char, 0) + 1
    
    for char in t:
        count[char] = count.get(char, 0) - 1
        if count[char] < 0:
            return False
    
    return True

# Test
print(is_anagram("anagram", "nagaram"))  # True
print(is_anagram("rat", "car"))  # False
```

### Problem 4: String Compression
```
Compress string using counts of repeated characters.

Input: chars = ["a","a","b","b","c","c","c"]
Output: 6, chars = ["a","2","b","2","c","3"]
```

**Solution O(n)**
```python
def compress(chars):
    write = 0
    read = 0
    
    while read < len(chars):
        char = chars[read]
        count = 0
        
        while read < len(chars) and chars[read] == char:
            read += 1
            count += 1
        
        chars[write] = char
        write += 1
        
        if count > 1:
            for digit in str(count):
                chars[write] = digit
                write += 1
    
    return write

# Test
chars = ["a","a","b","b","c","c","c"]
length = compress(chars)
print(length)  # 6
print(chars[:length])  # ["a","2","b","2","c","3"]
```

### Problem 5: Longest Substring Without Repeating Characters
```
Find length of longest substring without repeating characters.

Input: s = "abcabcbb"
Output: 3 ("abc")
```

**Solution O(n)**
```python
def length_of_longest_substring(s):
    char_set = set()
    left = 0
    max_length = 0
    
    for right in range(len(s)):
        while s[right] in char_set:
            char_set.remove(s[left])
            left += 1
        
        char_set.add(s[right])
        max_length = max(max_length, right - left + 1)
    
    return max_length

# Test
print(length_of_longest_substring("abcabcbb"))  # 3
print(length_of_longest_substring("bbbbb"))     # 1
```

### Problem 6: Reverse Words in a String
```
Reverse the order of words in a string.

Input: s = "the sky is blue"
Output: "blue is sky the"
```

**Solution O(n)**
```python
def reverse_words(s):
    words = s.split()
    return " ".join(words[::-1])

print(reverse_words("the sky is blue"))
```

### Problem 7: Longest Common Prefix
```
Find longest common prefix among array of strings.

Input: strs = ["flower", "flow", "flight"]
Output: "fl"
```

**Solution O(n*m)**
```python
def longest_common_prefix(strs):
    if not strs:
        return ""
    
    prefix = strs[0]
    
    for s in strs[1:]:
        while s.find(prefix) != 0:
            prefix = prefix[:-1]
            if not prefix:
                return ""
    
    return prefix

print(longest_common_prefix(["flower", "flow", "flight"]))  # "fl"
```

### Problem 8: First Unique Character
```
Find first non-repeating character index.

Input: s = "loveleetcode"
Output: 2 ("v")
```

**Solution O(n)**
```python
from collections import Counter

def first_unique_char(s):
    count = Counter(s)
    
    for i, char in enumerate(s):
        if count[char] == 1:
            return i
    
    return -1

print(first_unique_char("loveleetcode"))  # 2
```

### Problem 9: Valid Parentheses
```
Check if string has valid parentheses.

Input: s = "()[]{}"
Output: True
```

**Solution O(n)**
```python
def is_valid(s):
    stack = []
    mapping = {")": "(", "}": "{", "]": "["}
    
    for char in s:
        if char in mapping:
            if not stack or stack.pop() != mapping[char]:
                return False
        else:
            stack.append(char)
    
    return not stack

print(is_valid("()[]{}"))  # True
print(is_valid("([)]"))    # False
```

### Problem 10: Add Strings (Big Integer)
```
Add two non-negative integers represented as strings, without using int().

Input: num1 = "11", num2 = "123"
Output: "134"
```

**Solution O(n)**
```python
def add_strings(num1, num2):
    i, j = len(num1) - 1, len(num2) - 1
    carry = 0
    result = []
    
    while i >= 0 or j >= 0 or carry:
        d1 = int(num1[i]) if i >= 0 else 0
        d2 = int(num2[j]) if j >= 0 else 0
        total = d1 + d2 + carry
        result.append(str(total % 10))
        carry = total // 10
        i -= 1
        j -= 1
    
    return "".join(reversed(result))

print(add_strings("11", "123"))  # "134"
```

---

## Part 3: Common Mistakes to Avoid

```python
# ❌ Mistake 1: Assuming strings are mutable
s = "Hello"
# s[0] = "h"  # TypeError!

# ✅ Convert to list when needed

# ❌ Mistake 2: String concatenation in a loop (O(n²))
result = ""
for char in words:
    result += char + " "  # O(n²)!

# ✅ Use join
result = " ".join(words)  # O(n)

# ❌ Mistake 3: Slicing assumes contiguous; not using correct index
s[::-1]  # reverse

# ❌ Mistake 4: Not handling uppercase/lowercase in palindrome
# Always use .lower() before comparing

# ❌ Mistake 5: Forgetting alphanumeric filter in palindrome
# Skip non-alphanumeric characters with .isalnum()
```

---

## Part 4: Python String Tricks Cheat Sheet

```python
# Common operations
s[::-1]              # reverse
s.strip()            # remove whitespace
s.lower() / s.upper()

# Joining
", ".join(["a", "b"])   # "a, b"
"".join(reversed(s))    # reverse via join

# Splitting
s.split()           # split on whitespace
s.split(",")        # split on comma
s.splitlines()      # split on newlines

# Searching
s.find(sub)         # index or -1
s.index(sub)        # index or ValueError
s.count(sub)
s.startswith(prefix)
s.endswith(suffix)

# Replacing
s.replace(old, new)
s.translate(str.maketrans(...))  # multiple char replace

# Is-checks
s.isalpha()
s.isdigit()
s.isalnum()
s.islower()
s.isupper()

# Conversions
ord("A")      # 65
chr(65)       # "A"
int("5")      # 5
str(5)        # "5"

# Char frequency
from collections import Counter
Counter(s)    # sorted dict

# Code points / unicode
s.isascii()
len(s.encode("utf-8"))  # byte length
```

---

## Part 5: Interview Questions (30 minutes)

### Q1: Difference between string and array?
**Answer:** String is immutable in Python, array (list) is mutable. Strings support `.join()`, slicing, most sequence ops.

### Q2: How to check if two strings are anagrams?
**Answer:** Sort both and compare (O(n log n)), or use hash map / Counter (O(n)).

### Q3: What is string compression?
**Answer:** Replace repeated characters with character + count, e.g., "aaabbc" → "a3b2c". Return compressed length for in-place array version.

### Q4: How to reverse a string?
**Answer:** Two pointers swapping from both ends, or slicing `s[::-1]`.

### Q5: What is the time complexity of string concatenation?
**Answer:** O(n) for a single concat (creates new string). Repeated `+=` in a loop is O(n²) — use `.join()`.

### Q6: What is the time complexity of slicing a string?
**Answer:** O(k) where k is slice length — creates a new string.

### Q7: Difference between find() and index()?
**Answer:** `find()` returns -1 if not found; `index()` raises ValueError.

### Q8: How to count character frequency without Counter?
**Answer:** Use a dict: `count[char] = count.get(char, 0) + 1`.

### Q9: Why is a string immutable in Python?
**Answer:** Safety (hashable, usable as dict keys), caching/interned strings, thread safety.

### Q10: How to check if a string is a valid integer?
**Answer:** `s.isdigit()` handles digits; for negative/float use try/except `int(s)`.

---

## Part 6: 20+ Practice Problems

```
Easy:
1. Reverse string (LC 344)
2. Valid palindrome (LC 125)
3. Valid anagram (LC 242)
4. Roman to integer (LC 13)
5. Longest common prefix (LC 14)
6. First unique character (LC 387)
7. Valid parentheses (LC 20)
8. Reverse words in a string III (LC 557)
9. Length of last word (LC 58)
10. Is subsequence (LC 392)

Medium:
11. String compression (LC 443)
12. Longest substring without repeating (LC 3)
13. Group anagrams (LC 49)
14. Find all anagrams in string (LC 438)
15. Add strings (LC 415)
16. Multiply strings (LC 43)
17. Decode string (LC 394)
18. Palindromic substrings (LC 647)

Hard:
19. Minimum window substring (LC 76)
20. Word break II (LC 140)
21. Interleaving string (LC 97)
22. Regular expression matching (LC 10)
```

---

## Part 7: Daily Practice (30 minutes)

### Today's Problems
```
1. Reverse String (Easy) ✅
2. Valid Palindrome (Easy) ✅
3. Valid Anagram (Easy) ✅
4. String Compression (Medium) ✅
5. Longest Substring Without Repeating (Medium) ✅
6. Reverse Words in a String (Medium) ✅
7. Longest Common Prefix (Easy) ✅
8. First Unique Character (Easy) ✅
9. Valid Parentheses (Easy) ✅
10. Add Strings (Easy) ✅
```

### Tomorrow's Preview
```
Day 6: Anagram + Palindrome Problems
- Group anagrams
- Find all anagrams in string
- Palindrome problems
- String matching
```

---

## Summary

```
Today's Topics:
- String basics, operations
- Common string problems
- 10 problems solved
- Common mistakes and tricks

Key Takeaways:
- String is immutable in Python
- Use two pointers for palindrome
- Use hash map for anagram
- Use join, not += in loops
- Sliding window for substring problems
```
