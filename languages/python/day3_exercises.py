"""
Day 3 Exercises: Strings and Collections
Practice these to solidify your understanding.
Scientific Method: Predict -> Run -> Analyze
"""

print("=" * 60)
print("EXERCISE 1: String reversal")
print("=" * 60)

# TODO: Reverse a string without using [::-1] or reversed()
# Example: "hello" -> "olleh"
 
def reverse_string(s):
    # Your code here:
    pass

print(f"reverse_string('hello') = {reverse_string('hello')}")
print(f"reverse_string('Python') = {reverse_string('Python')}")
print()

print("=" * 60)
print("EXERCISE 2: Count vowels")
print("=" * 60)

# TODO: Count the number of vowels in a string
# Example: "Hello World" -> 3 vowels

def count_vowels(s):
    # Your code here:
    pass

print(f"count_vowels('Hello World') = {count_vowels('Hello World')}")
print(f"count_vowels('AEIOU') = {count_vowels('AEIOU')}")
print()

print("=" * 60)
print("EXERCISE 3: Palindrome checker")
print("=" * 60)

# TODO: Check if a string is a palindrome (reads same forwards and backwards)
# Ignore case and spaces
# Example: "racecar" -> True, "Race Car" -> True

def is_palindrome(s):
    # Your code here:
    pass

print(f"is_palindrome('racecar') = {is_palindrome('racecar')}")
print(f"is_palindrome('Race Car') = {is_palindrome('Race Car')}")
print(f"is_palindrome('hello') = {is_palindrome('hello')}")
print()

print("=" * 60)
print("EXERCISE 4: List operations")
print("=" * 60)

# TODO: Given a list of numbers, return a new list with:
# 1. All even numbers
# 2. All numbers squared
# 3. Sum of all numbers

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Your code here:
evens = []  # List of even numbers
squares = []  # List of squares
total = 0  # Sum

print(f"Original: {numbers}")
print(f"Evens: {evens}")
print(f"Squares: {squares}")
print(f"Sum: {total}")
print()

print("=" * 60)
print("EXERCISE 5: Dictionary from list")
print("=" * 60)

# TODO: Given a list of words, create a dictionary with word as key and length as value
# Example: ["hello", "world", "python"] -> {"hello": 5, "world": 5, "python": 6}

words = ["machine", "learning", "artificial", "intelligence"]

# Your code here:
word_lengths = {}

print(f"Words: {words}")
print(f"Word lengths: {word_lengths}")
print()

print("=" * 60)
print("EXERCISE 6: Merge dictionaries")
print("=" * 60)

# TODO: Merge two dictionaries. If a key exists in both, sum the values.
# Example: {"a": 1, "b": 2} + {"b": 3, "c": 4} -> {"a": 1, "b": 5, "c": 4}

dict1 = {"a": 1, "b": 2, "c": 3}
dict2 = {"b": 4, "c": 5, "d": 6}

# Your code here:
merged = {}

print(f"dict1: {dict1}")
print(f"dict2: {dict2}")
print(f"Merged: {merged}")
print()

print("=" * 60)
print("EXERCISE 7: Set operations")
print("=" * 60)

# TODO: Find common elements between two lists using sets
# Also find elements unique to each list

list1 = [1, 2, 3, 4, 5, 6]
list2 = [4, 5, 6, 7, 8, 9]

# Your code here:
common = []
unique_to_list1 = []
unique_to_list2 = []

print(f"list1: {list1}")
print(f"list2: {list2}")
print(f"Common: {common}")
print(f"Unique to list1: {unique_to_list1}")
print(f"Unique to list2: {unique_to_list2}")
print()

print("=" * 60)
print("EXERCISE 8: String compression")
print("=" * 60)

# TODO: Compress a string using counts of repeated characters
# Example: "aabcccccaaa" -> "a2b1c5a3"
# If compressed string is not smaller, return original

def compress_string(s):
    # Your code here:
    pass

print(f"compress_string('aabcccccaaa') = {compress_string('aabcccccaaa')}")
print(f"compress_string('abcdef') = {compress_string('abcdef')}")
print()

print("=" * 60)
print("EXERCISE 9: Anagram checker")
print("=" * 60)

# TODO: Check if two strings are anagrams (same characters, different order)
# Ignore case and spaces
# Example: "listen" and "silent" -> True

def are_anagrams(s1, s2):
    # Your code here:
    pass

print(f"are_anagrams('listen', 'silent') = {are_anagrams('listen', 'silent')}")
print(f"are_anagrams('hello', 'world') = {are_anagrams('hello', 'world')}")
print()

print("=" * 60)
print("EXERCISE 10: Group anagrams (Interview Classic!)")
print("=" * 60)

# TODO: Given a list of strings, group anagrams together
# Example: ["eat", "tea", "tan", "ate", "nat", "bat"]
# Output: [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]

def group_anagrams(words):
    # Your code here:
    pass

words = ["eat", "tea", "tan", "ate", "nat", "bat"]
print(f"Words: {words}")
print(f"Grouped: {group_anagrams(words)}")
print()

print("=" * 60)
print("COMPLETE! Run your code and check outputs.")
print("=" * 60)
