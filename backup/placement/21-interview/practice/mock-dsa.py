"""
DSA Mock Interview — Random Problem Generator
Run: python placement/21-interview/practice/mock-dsa.py
"""

import random
import time

PROBLEMS = {
    "Arrays": [
        ("Two Sum", "Find indices of two numbers that sum to target"),
        ("Maximum Subarray", "Find contiguous subarray with largest sum"),
        ("Product of Array Except Self", "Compute product of array except current index"),
    ],
    "Strings": [
        ("Longest Substring Without Repeating Characters", "Sliding window problem"),
        ("Valid Anagram", "Check if two strings are anagrams"),
        ("Group Anagrams", "Group anagrams together"),
    ],
    "Linked Lists": [
        ("Reverse Linked List", "Reverse a singly linked list"),
        ("Merge Two Sorted Lists", "Merge two sorted linked lists"),
        ("Detect Cycle", "Detect cycle in linked list"),
    ],
    "Dynamic Programming": [
        ("Climbing Stairs", "Count ways to climb n stairs"),
        ("Coin Change", "Minimum coins to make amount"),
        ("Longest Common Subsequence", "Find LCS of two strings"),
    ],
    "Trees": [
        ("Maximum Depth of Binary Tree", "Find max depth"),
        ("Invert Binary Tree", "Mirror the tree"),
        ("Validate BST", "Check if tree is BST"),
    ],
    "Graphs": [
        ("Number of Islands", "Count connected 1s in grid"),
        ("Course Schedule", "Detect cycle in directed graph"),
        ("Clone Graph", "Deep copy of graph"),
    ]
}

PATTERNS = {
    "Sliding Window": "Contiguous subarray/substring",
    "Two Pointers": "Sorted array, find pair",
    "Binary Search": "Sorted data, find element",
    "BFS": "Shortest path, level order",
    "DFS": "All paths, connected components",
    "Backtracking": "All permutations/combinations",
    "Topological Sort": "Dependency resolution",
    "Union Find": "Connected components, disjoint sets",
    "Heap": "K-th largest/smallest, merge K sorted",
    "Trie": "Prefix matching, autocomplete",
}

def run_mock():
    print("=" * 60)
    print("           DSA MOCK INTERVIEW SIMULATOR")
    print("=" * 60)
    
    # Pick random category and problem
    category = random.choice(list(PROBLEMS.keys()))
    problem_name, problem_desc = random.choice(PROBLEMS[category])
    
    print(f"\n📂 Category: {category}")
    print(f"📝 Problem: {problem_name}")
    print(f"📖 Description: {problem_desc}")
    
    # Suggest pattern
    pattern = random.choice(list(PATTERNS.keys()))
    print(f"\n💡 Hint: This could use the '{pattern}' pattern")
    print(f"   {PATTERNS[pattern]}")
    
    # Timer
    print("\n⏱️  Timer: 25:00 — GO!")
    input("\nPress Enter when you have a solution...")
    
    print("\n✅ Time's up! Your solution checklist:")
    print("   [ ] Brute force approach identified")
    print("   [ ] Time/Space complexity analyzed")
    print("   [ ] Optimal solution implemented")
    print("   [ ] Edge cases handled (empty, single, negatives)")
    print("   [ ] Code compiles and runs")
    
    print("\n📋 Interview self-evaluation:")
    print("   1. Did I understand the problem before coding?")
    print("   2. Did I communicate my thought process?")
    print("   3. Did I consider edge cases?")
    print("   4. Did I analyze time/space complexity?")
    print("   5. Did I test with sample inputs?")

if __name__ == "__main__":
    run_mock()
