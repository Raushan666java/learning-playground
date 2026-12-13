# Python Strings

---

## Learning Objectives
- Understand what strings are
- Master string operations and methods
- Learn string formatting
- Practice with real examples

---

## 1. What is a String?

A string is a sequence of characters enclosed in quotes.

```python
name = "Raushan"
message = 'Hello World'
multi_line = """This is
a multi-line string"""
```

---

## 2. String Creation

### Single and Double Quotes
```python
# Both are the same
s1 = "Hello"
s2 = 'Hello'

# Quote inside string
s3 = "It's a good day"  # ✅
s4 = 'It\'s a good day'  # ✅ (escape quote)
s5 = "He said \"Hello\""  # ✅
```

### Triple Quotes (Multi-line)
```python
# Multi-line string
text = """This is
a multi-line
string"""

# Also works with triple single quotes
text2 = '''This is
a multi-line
string'''
```

### Escape Characters
```python
# Common escape characters
print("Hello\nWorld")    # New line
print("Hello\tWorld")    # Tab
print("Hello\\World")    # Backslash
print("He said \"Hi\"")  # Quote
print("Line1\rLine2")    # Carriage return
```

---

## 3. String Indexing

```python
name = "Raushan"

# Indexing (0-based)
print(name[0])    # R
print(name[1])    # a
print(name[-1])   # n (last character)
print(name[-2])   # a (second to last)

# Slicing
print(name[0:3])  # Rau (start:end)
print(name[2:])   # ushan (from index 2 to end)
print(name[:5])   # Raush (from start to index 4)
print(name[::2])  # Run (every 2nd character)
print(name[::-1]) # nahsuaR (reversed)
```

### String is Immutable
```python
name = "Raushan"
# name[0] = "r"  # ❌ TypeError

# Create new string instead
name = "r" + name[1:]  # "raushan"
```

---

## 4. String Operations

### Concatenation
```python
first = "Raushan"
last = "Kumar"

# Using +
full_name = first + " " + last
print(full_name)  # Raushan Kumar

# Using join
full_name = " ".join([first, last])
print(full_name)  # Raushan Kumar
```

### Repetition
```python
# Repeat string
print("Ha" * 3)  # HaHaHa
print("-" * 20)  # --------------------
```

### Membership
```python
name = "Raushan"

print("Rau" in name)    # True
print("xyz" in name)    # False
print("xyz" not in name)  # True
```

---

## 5. String Methods

### Case Methods
```python
text = "Hello World"

print(text.upper())       # HELLO WORLD
print(text.lower())       # hello world
print(text.title())       # Hello World
print(text.capitalize())  # Hello world
print(text.swapcase())    # hELLO wORLD
```

### Search Methods
```python
text = "Hello World, Hello Python"

print(text.find("Hello"))     # 0 (first occurrence)
print(text.find("Hello", 1))  # 13 (start from index 1)
print(text.rfind("Hello"))    # 13 (last occurrence)
print(text.count("Hello"))    # 2

print(text.startswith("Hello"))  # True
print(text.endswith("Python"))   # True

print(text.index("Hello"))     # 0 (like find, but raises error if not found)
# print(text.index("xyz"))     # ❌ ValueError
```

### Strip Methods
```python
text = "  Hello World  "

print(text.strip())       # "Hello World" (both sides)
print(text.lstrip())      # "Hello World  " (left side)
print(text.rstrip())      # "  Hello World" (right side)

# Strip specific characters
text2 = "###Hello###"
print(text2.strip("#"))   # "Hello"
```

### Replace Methods
```python
text = "Hello World"

print(text.replace("World", "Python"))  # Hello Python
print(text.replace("l", "L", 2))        # HeLLo World (replace first 2)
```

### Split and Join
```python
# Split string to list
text = "Hello,World,Python"
words = text.split(",")
print(words)  # ['Hello', 'World', 'Python']

# Split with limit
text2 = "one-two-three-four"
print(text2.split("-", 2))  # ['one', 'two', 'three-four']

# Join list to string
words = ['Hello', 'World']
print(" ".join(words))  # "Hello World"
print(",".join(words))  # "Hello,World"
```

### Validation Methods
```python
print("Hello".isalpha())      # True (only letters)
print("123".isdigit())        # True (only digits)
print("Hello123".isalnum())   # True (letters and digits)
print("  ".isspace())         # True (only whitespace)
print("Hello".isupper())      # False
print("HELLO".isupper())      # True
print("hello".islower())      # True
```

---

## 6. String Formatting

### f-strings (Recommended)
```python
name = "Raushan"
age = 25
height = 5.9

# Basic
print(f"Name: {name}")

# Expressions
print(f"Name: {name.upper()}")

# Calculations
print(f"Age in 5 years: {age + 5}")

# Format numbers
pi = 3.14159
print(f"Pi: {pi:.2f}")  # 3.14

# Align
print(f"{'Left':<10}")    # Left      
print(f"{'Right':>10}")   #       Right
print(f"{'Center':^10}")  #   Center  
print(f"{'Fill':*^10}")  # ***Fill***
```

### format() Method
```python
# Positional
print("Hello {}".format("World"))
print("Hello {} {}".format("World", "Python"))

# Named
print("Hello {name}".format(name="Raushan"))

# Index
print("{0} {1} {0}".format("Hello", "World"))
```

### % Formatting (Old Style)
```python
name = "Raushan"
age = 25

print("Name: %s" % name)
print("Age: %d" % age)
print("Pi: %.2f" % 3.14159)
```

---

## 7. String Constants

```python
import string

# ASCII letters and digits
print(string.ascii_letters)   # abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ
print(string.ascii_lowercase) # abcdefghijklmnopqrstuvwxyz
print(string.ascii_uppercase) # ABCDEFGHIJKLMNOPQRSTUVWXYZ
print(string.digits)          # 0123456789
print(string.punctuation)     # !"#$%&'()*+,-./:;<=>?@[\]^_`{|}~

# Whitespace
print(string.whitespace)      # space, tab, newline, etc.
```

---

## 8. Real-World Examples

### Example 1: Email Validator
```python
def is_valid_email(email):
    if "@" not in email:
        return False
    if "." not in email:
        return False
    if email.startswith("@") or email.endswith("@"):
        return False
    return True

print(is_valid_email("raushan@example.com"))  # True
print(is_valid_email("invalid"))              # False
```

### Example 2: Password Strength
```python
def check_password(password):
    if len(password) < 8:
        return "Weak: Too short"
    if not any(c.isupper() for c in password):
        return "Weak: No uppercase"
    if not any(c.islower() for c in password):
        return "Weak: No lowercase"
    if not any(c.isdigit() for c in password):
        return "Weak: No digit"
    return "Strong"

print(check_password("Password123"))  # Strong
print(check_password("weak"))         # Weak: Too short
```

### Example 3: Word Counter
```python
def count_words(text):
    words = text.split()
    return len(words)

text = "Hello World, this is a test"
print(f"Word count: {count_words(text)}")  # 6
```

### Example 4: Name Formatter
```python
def format_name(first, last):
    return f"{first.strip().title()} {last.strip().title()}"

print(format_name("  raushan  ", "kumar"))  # Raushan Kumar
```

---

## 9. Exercises

### Exercise 1: String Reversal
```python
# Reverse a string without using [::-1]
text = "Hello"

# Write your code here
```

### Exercise 2: Character Counter
```python
# Count occurrences of each character
text = "hello world"

# Write your code here
```

### Exercise 3: Palindrome Check
```python
# Check if string is palindrome
word = "racecar"

# Write your code here
```

### Exercise 4: Caesar Cipher
```python
# Encrypt text by shifting letters
text = "Hello"
shift = 3

# Write your code here
```

---

## 10. Interview Questions

### Q1: What is the difference between find() and index()?
**Answer:**
- `find()` returns -1 if not found
- `index()` raises ValueError if not found

```python
text = "Hello"
print(text.find("xyz"))   # -1
# print(text.index("xyz"))  # ❌ ValueError
```

**Interview tip:** Use `find()` when you're not sure if substring exists.

### Q2: How are strings immutable in Python?
**Answer:**
- Cannot change individual characters
- Must create new string for modifications
- Strings can be dictionary keys (hashable)

```python
s = "hello"
# s[0] = "H"  # ❌ TypeError
s = "H" + s[1:]  # ✅ Create new string
```

**Memory implication:** Every string modification creates a new object.

### Q3: What is string interning?
**Answer:**
Python stores only one copy of identical strings to save memory.

```python
a = "hello"
b = "hello"
print(a is b)  # True (same object)
```

**Interview tip:** Interning works for small strings and identifiers, not for all strings.

### Q4: Difference between join() and + for concatenation?
**Answer:**
- `join()` is more efficient for multiple concatenations
- `+` creates new string each time (O(n²) for n concatenations)

```python
# Efficient (O(n))
words = ["Hello", "World"]
result = " ".join(words)

# Less efficient for many concatenations (O(n²))
result = ""
for word in words:
    result += word + " "
```

### Q5: What are f-strings?
**Answer:**
Formatted string literals (Python 3.6+). Fast, readable way to embed expressions in strings.

```python
name = "Raushan"
print(f"Hello, {name}!")  # Hello, Raushan!
```

**Interview tip:** f-strings are the recommended way to format strings in Python.

### Q6: What is the difference between isalpha(), isdigit(), isalnum()?
**Answer:**
- `isalpha()`: Only letters
- `isdigit()`: Only numbers
- `isalnum()`: Letters and numbers

```python
print("ABC".isalpha())     # True
print("123".isalpha())     # False
print("123".isdigit())     # True
print("ABC123".isalnum())  # True
```

### Q7: How to reverse a string?
**Answer:** Use slicing or loop.

```python
s = "Hello"
print(s[::-1])  # olleH

# Without slicing
reversed_s = "".join(reversed(s))
print(reversed_s)  # olleH
```

### Q8: How to check if a string is a palindrome?
**Answer:** Compare string with its reverse.

```python
def is_palindrome(s):
    s = s.lower().replace(" ", "")
    return s == s[::-1]

print(is_palindrome("racecar"))        # True
print(is_palindrome("A man a plan"))   # False (complex)
```

### Q9: How to count vowels in a string?
**Answer:** Iterate and check each character.

```python
def count_vowels(s):
    return sum(1 for c in s.lower() if c in "aeiou")

print(count_vowels("Hello World"))  # 3
```

### Q10: What is the difference between split() and splitlines()?
**Answer:**
- `split()`: Splits by whitespace
- `splitlines()`: Splits by line breaks

```python
text = "Line1\nLine2\nLine3"
print(text.split())       # ['Line1', 'Line2', 'Line3']
print(text.splitlines())  # ['Line1', 'Line2', 'Line3']

# split() by space keeps empty strings
print("a  b".split(" "))  # ['a', '', 'b']
```

### Q11: How to remove whitespace from a string?
**Answer:** Use strip() or replace().

```python
text = "  Hello World  "
print(text.strip())       # "Hello World"
print(text.replace(" ", ""))  # "HelloWorld"
```

### Q12: How to convert string to list of characters?
**Answer:** Use list() or split().

```python
s = "Hello"
print(list(s))       # ['H', 'e', 'l', 'l', 'o']
print(s.split())     # ['Hello']
```

### Q13: What is the difference between rstrip() and lstrip()?
**Answer:**
- `rstrip()`: Removes whitespace from right
- `lstrip()`: Removes whitespace from left

```python
text = "  Hello  "
print(text.rstrip())  # "  Hello"
print(text.lstrip())  # "Hello  "
```

### Q14: How to check if string starts with multiple options?
**Answer:** Use tuple with startswith().

```python
s = "file.py"
print(s.startswith(("file", "dir")))  # True
```

### Q15: How to capitalize first letter of each word?
**Answer:** Use title() method.

```python
text = "hello world python"
print(text.title())  # Hello World Python
```

---

## 11. 50+ Practice Problems

### Easy (15 Problems)
```python
# 1. Reverse a string
def reverse_string(s):
    return s[::-1]
print(reverse_string("Hello"))  # olleH

# 2. Check palindrome
def is_palindrome(s):
    return s == s[::-1]
print(is_palindrome("racecar"))  # True

# 3. Count vowels
def count_vowels(s):
    return sum(1 for c in s.lower() if c in "aeiou")
print(count_vowels("Hello"))  # 2

# 4. Count words
def count_words(s):
    return len(s.split())
print(count_words("Hello World Python"))  # 3

# 5. Upper/lower
def toggle_case(s):
    return s.upper() if s.islower() else s.lower()
print(toggle_case("hello"))  # HELLO

# 6. Remove spaces
def remove_spaces(s):
    return s.replace(" ", "")
print(remove_spaces("H e l l o"))  # Hello

# 7. Check anagram
def is_anagram(s1, s2):
    return sorted(s1) == sorted(s2)
print(is_anagram("listen", "silent"))  # True

# 8. Extract digits
def extract_digits(s):
    return "".join(c for c in s if c.isdigit())
print(extract_digits("abc123def456"))  # 123456

# 9. First and last char
def first_last(s):
    if len(s) < 2:
        return ""
    return s[:2] + s[-2:]
print(first_last("Hello"))  # Helo

# 10. Count uppercase
def count_upper(s):
    return sum(1 for c in s if c.isupper())
print(count_upper("Hello World"))  # 2

# 11. Replace vowels
def replace_vowels(s):
    for v in "aeiouAEIOU":
        s = s.replace(v, "*")
    return s
print(replace_vowels("Hello"))  # H*ll*

# 12. Remove duplicates
def remove_duplicates(s):
    result = ""
    for c in s:
        if c not in result:
            result += c
    return result
print(remove_duplicates("hello"))  # helo

# 13. Capitalize first
def capitalize(s):
    return s[0].upper() + s[1:]
print(capitalize("hello"))  # Hello

# 14. Check alphanumeric
def is_alnum(s):
    return s.isalnum()
print(is_alnum("Hello123"))  # True

# 15. Count specific char
def count_char(s, ch):
    return s.count(ch)
print(count_char("hello", "l"))  # 2
```

### Medium (20 Problems)
```python
# 16. Longest word in string
def longest_word(s):
    words = s.split()
    return max(words, key=len) if words else ""
print(longest_word("Hello World Python Programming"))  # Programming

# 17. First non-repeating character
def first_non_repeating(s):
    for c in s:
        if s.count(c) == 1:
            return c
    return None
print(first_non_repeating("swiss"))  # w

# 18. Check if string is rotation
def is_rotation(s1, s2):
    return len(s1) == len(s2) and s2 in s1 + s1
print(is_rotation("abcde", "cdeab"))  # True

# 19. Remove characters
def remove_chars(s, chars):
    return "".join(c for c in s if c not in chars)
print(remove_chars("hello", "lo"))  # he

# 20. String compression
def compress(s):
    result = ""
    count = 1
    for i in range(len(s)):
        if i + 1 < len(s) and s[i] == s[i + 1]:
            count += 1
        else:
            result += s[i] + str(count)
            count = 1
    return result if len(result) < len(s) else s
print(compress("aaabbbccc"))  # a3b3c3

# 21. Find longest palindrome substring
def longest_palindrome(s):
    longest = ""
    for i in range(len(s)):
        for j in range(i, len(s)):
            sub = s[i:j+1]
            if sub == sub[::-1] and len(sub) > len(longest):
                longest = sub
    return longest
print(longest_palindrome("babad"))  # bab or aba

# 22. Convert camelCase to snake_case
def to_snake(s):
    result = ""
    for c in s:
        if c.isupper():
            result += "_" + c.lower()
        else:
            result += c
    return result.lstrip("_")
print(to_snake("helloWorld"))  # hello_world

# 23. Check balanced brackets
def is_balanced(s):
    stack = []
    pairs = {"}": "{", ")": "(", "]": "["}
    for c in s:
        if c in "{[(":
            stack.append(c)
        elif c in "}])":
            if not stack or stack.pop() != pairs[c]:
                return False
    return len(stack) == 0
print(is_balanced("{[]}"))  # True
print(is_balanced("{]"))    # False

# 24. Count unique characters
def unique_chars(s):
    return len(set(s))
print(unique_chars("hello"))  # 4

# 25. Find duplicate characters
def duplicate_chars(s):
    from collections import Counter
    return [c for c, count in Counter(s).items() if count > 1]
print(duplicate_chars("hello"))  # ['l']

# 26. Check if string has all unique
def all_unique(s):
    return len(s) == len(set(s))
print(all_unique("helo"))  # True
print(all_unique("hello"))  # False

# 27. Remove vowels
def remove_vowels(s):
    return "".join(c for c in s if c.lower() not in "aeiou")
print(remove_vowels("Hello World"))  # Hll Wrld

# 28. Sort characters
def sort_chars(s):
    return "".join(sorted(s))
print(sort_chars("dcba"))  # abcd

# 29. Reverse words
def reverse_words(s):
    return " ".join(s.split()[::-1])
print(reverse_words("Hello World Python"))  # Python World Hello

# 30. Check pangram
def is_pangram(s):
    import string
    alphabet = set(string.ascii_lowercase)
    return alphabet.issubset(set(s.lower()))
print(is_pangram("The quick brown fox jumps over the lazy dog"))  # True

# 31. String to integer
def string_to_int(s):
    s = s.strip()
    result = 0
    sign = 1
    if s and s[0] in "+-":
        if s[0] == "-":
            sign = -1
        s = s[1:]
    for c in s:
        if c.isdigit():
            result = result * 10 + int(c)
        else:
            break
    return sign * result
print(string_to_int("  -123abc"))  # -123

# 32. Anagram groups
def group_anagrams(words):
    from collections import defaultdict
    groups = defaultdict(list)
    for word in words:
        groups["".join(sorted(word))].append(word)
    return list(groups.values())
print(group_anagrams(["eat", "tea", "tan", "ate", "nat"]))
# [['eat', 'tea', 'ate'], ['tan', 'nat']]

# 33. Find common characters
def common_chars(s1, s2):
    return "".join(c for c in s1 if c in s2)
print(common_chars("hello", "world"))  # lo

# 34. Longest common prefix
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
print(longest_common_prefix(["flower", "flow", "flight"]))  # fl

# 35. Check substring count
def substring_count(s, sub):
    return s.count(sub)
print(substring_count("hellohello", "hello"))  # 2
```

### Hard (15 Problems)
```python
# 36. Find all permutations
def permutations(s, prefix=""):
    if len(s) == 0:
        print(prefix)
    else:
        for i in range(len(s)):
            permutations(s[:i] + s[i+1:], prefix + s[i])
# permutations("abc")

# 37. Edit distance
def edit_distance(s1, s2):
    m, n = len(s1), len(s2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i-1] == s2[j-1]:
                dp[i][j] = dp[i-1][j-1]
            else:
                dp[i][j] = 1 + min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1])
    return dp[m][n]
print(edit_distance("kitten", "sitting"))  # 3

# 38. Longest common subsequence
def lcs(s1, s2):
    m, n = len(s1), len(s2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i-1] == s2[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1
            else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])
    return dp[m][n]
print(lcs("abcde", "ace"))  # 3

# 39. Wildcard matching
def is_match(s, pattern):
    m, n = len(s), len(pattern)
    dp = [[False] * (n + 1) for _ in range(m + 1)]
    dp[0][0] = True
    for j in range(1, n + 1):
        if pattern[j-1] == "*":
            dp[0][j] = dp[0][j-1]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if pattern[j-1] in ("?", s[i-1]):
                dp[i][j] = dp[i-1][j-1]
            elif pattern[j-1] == "*":
                dp[i][j] = dp[i-1][j] or dp[i][j-1]
    return dp[m][n]
print(is_match("adceb", "*a*b"))  # True

# 40. Minimum window substring
def min_window(s, t):
    from collections import Counter
    if not s or not t:
        return ""
    need = Counter(t)
    have = {}
    left = 0
    min_len = float('inf')
    min_start = 0
    matches = 0
    required = len(need)
    for right, char in enumerate(s):
        have[char] = have.get(char, 0) + 1
        if char in need and have[char] == need[char]:
            matches += 1
        while matches == required:
            if right - left + 1 < min_len:
                min_len = right - left + 1
                min_start = left
            left_char = s[left]
            have[left_char] -= 1
            if left_char in need and have[left_char] < need[left_char]:
                matches -= 1
            left += 1
    return s[min_start:min_start + min_len] if min_len != float('inf') else ""
print(min_window("ADOBECODEBANC", "ABC"))  # BANC
```

---

## 12. Common Mistakes to Avoid

```python
# ❌ Mistake 1: Using + for many concatenations (O(n²))
result = ""
for i in range(1000):
    result += str(i)  # Bad!

# ✅ Correct: Use join (O(n))
result = "".join(str(i) for i in range(1000))

# ❌ Mistake 2: Modifying immutable string
s = "hello"
# s[0] = "H"  # TypeError

# ✅ Correct: Create new string
s = "H" + s[1:]

# ❌ Mistake 3: Using == instead of == for content
a = "hello"
b = "".join(["h", "e", "l", "l", "o"])
print(a is b)   # False (may be different objects)
print(a == b)   # True (same content)

# ❌ Mistake 4: Not handling IndexError
s = "Hello"
# print(s[10])  # IndexError

# ✅ Correct
if len(s) > 10:
    print(s[10])

# ❌ Mistake 5: Confusing isdigit and isdecimal
print("123".isdigit())    # True
print("12³".isdigit())    # True
print("12³".isdecimal())  # False
```

## 13. Summary

| Method | Description | Example |
|--------|-------------|---------|
| upper() | Convert to uppercase | "hello".upper() → "HELLO" |
| lower() | Convert to lowercase | "HELLO".lower() → "hello" |
| strip() | Remove whitespace | " hi ".strip() → "hi" |
| split() | Split to list | "a,b".split(",") → ["a","b"] |
| join() | Join list to string | " ".join(["a","b"]) → "a b" |
| find() | Find substring (returns -1) | "hello".find("ll") → 2 |
| replace() | Replace substring | "hello".replace("l","L") → "heLLo" |
| startswith() | Check start | "hello".startswith("he") → True |
| endswith() | Check end | "hello".endswith("lo") → True |

---

## 14. Quick Reference Card

```python
# String creation
s = "Hello"
s = 'Hello'
s = """Multi-line"""

# Indexing and slicing
s[0]     # First character
s[-1]    # Last character
s[0:3]   # First 3 characters
s[::-1]  # Reversed

# Common operations
s.upper()       # Uppercase
s.lower()       # Lowercase
s.strip()       # Remove whitespace
s.split(",")    # Split by delimiter
",".join(list)  # Join list
s.replace(a, b) # Replace a with b
len(s)          # Length
s in text       # Membership

# Formatting
f"Hello {name}"       # f-string
"Hello {}".format(n)  # format()
"%s %d" % (s, n)      # old style

# Validation
s.isalpha()   # Only letters
s.isdigit()   # Only digits
s.isalnum()   # Letters and digits
s.isupper()   # All uppercase
s.islower()   # All lowercase
```

---

## 15. Time Complexity Cheat Sheet

```
Operation                     Time Complexity
──────────────────────────────────────────────
String indexing               O(1)
String slicing                O(k) - k is slice length
len(s)                        O(1)
s in text                     O(n)
s.count(sub)                  O(n)
s.find(sub)                   O(n)
s.replace(a, b)               O(n)
s.split(" ")                  O(n)
" ".join(list)                O(n)
String == comparison          O(n)
String concatenation (+)      O(n) per operation
```

---

## Next: Lists
We'll cover list operations, methods, and list comprehensions.
