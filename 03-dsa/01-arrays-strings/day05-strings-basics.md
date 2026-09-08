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

---

## Part 3: Interview Questions (30 minutes)

### Q1: What is the difference between string and array?
**Answer:** String is immutable in Python, array (list) is mutable.

### Q2: How to check if two strings are anagrams?
**Answer:** Sort both and compare, or use hash map to count characters.

### Q3: What is string compression?
**Answer:** Replace repeated characters with character + count.

### Q4: How to reverse a string?
**Answer:** Use two pointers from both ends, swap characters.

### Q5: What is the time complexity of string concatenation?
**Answer:** O(n) - Need to create new string.

---

## Part 4: Daily Practice (30 minutes)

### Today's Problems
```
1. Reverse String (Easy) ✅
2. Valid Palindrome (Easy) ✅
3. Valid Anagram (Easy) ✅
4. String Compression (Medium) ✅
5. Longest Substring Without Repeating (Medium) ✅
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
- 5 problems solved

Key Takeaways:
- String is immutable in Python
- Use two pointers for palindrome
- Use hash map for anagram
- Sliding window for substring problems
```
