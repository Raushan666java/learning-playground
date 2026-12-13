# Confirmed by execution: True False. 
# - "anagram" vs "nagaram" → True ✓ (same letters)
# - "rat" vs "car" → False ✓ (different letters, though same length — your original trap caught and fixed)
# Both approaches work (Counter and sorted). That's the two ways to solve anagram in an interview:
# "Counter compares letter counts in O(n); sorted compares reordered strings in O(n log n). Counter is the optimised answer."
# Logging Problem 2 solved — that's 2 of 5 in Mini-Test #1:
# $ python "C:\xampp\htdocs\learning-playground\tracker\study_tracker.py" log 26 "Valid Anagram solved: Counter(s)==Counter(t) for O(n); caught length-only trap (rat/car both len 3 but False)" 1 2>&1; python "C:\xampp\htdocs\learning-playground\tracker\study_tracker.py" skill "anagram - letter counts" mastered 2>&1
# Logged answer for Q26: correct
# Skill 'anagram - letter counts' -> mastered
# Skill certified: "anagram - letter counts" → mastered.
# Scoreboard
# Problem 1  Two Sum            ✓  O(n)   dict
# Problem 2  Valid Anagram      ✓  O(n)   Counter
# Problem 3  Binary Search      →  waiting
# Problem 4  Max Subarray       →
# Problem 5  BST Inorder        →
# Problem 3 — Binary Search (Easy):
nums = [-1, 0, 3, 5, 9, 12]    # sorted
target = 9
# Return INDEX of 9 → ?   (time carefully!)

# second case:
target = 2
# Wait if not found → what should you return?
# Pattern to use: the "halving" search. When you look at the middle, ask: too high? too low? half the array dies each step. Complexity answer: O(log n).
# Solve it independently. Post your code, both answers, and the not-found behavior.

# binary search

def binary_search(nums, target):
    left, right = 0, len(nums) - 1
    while left <= right:
        mid = (left + right) // 2
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1

print(binary_search(nums, target))
