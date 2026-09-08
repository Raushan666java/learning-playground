"""
Coding Round Simulator
- Picks 2 DSA problems (Easy + Medium) from a built-in bank
- Sets a 45-minute timer
- Tracks scores across rounds via tracker/mock-scores.json
- Terminal UI only, no external dependencies
"""

import json
import random
import time
import os
import sys

SCORES_FILE = os.path.join(
    os.path.dirname(__file__), "..", "..", "..", "tracker", "mock-scores.json"
)
SCORES_FILE = os.path.normpath(SCORES_FILE)
ROUND_TIME = 45 * 60  # 45 minutes in seconds

PROBLEM_BANK = {
    "easy": [
        {
            "title": "Two Sum",
            "statement": "Given an array of integers nums and an integer target, return indices of the two numbers that add up to target.\n\nExample:\n  nums = [2, 7, 11, 15], target = 9\n  Output: [0, 1]  (because nums[0] + nums[1] == 9)",
        },
        {
            "title": "Palindrome Number",
            "statement": "Given an integer x, return True if x is a palindrome, and False otherwise.\n\nExample:\n  x = 121  ->  True\n  x = -121 ->  False",
        },
        {
            "title": "Fizz Buzz",
            "statement": "Given an integer n, return a string array answer (1-indexed) where:\n  - answer[i] = 'FizzBuzz' if i is divisible by 3 and 5\n  - answer[i] = 'Fizz' if i is divisible by 3\n  - answer[i] = 'Buzz' if i is divisible by 5\n  - answer[i] = str(i) otherwise",
        },
        {
            "title": "Reverse String",
            "statement": "Write a function that reverses a string in-place.\n\nExample:\n  Input:  ['h','e','l','l','o']\n  Output: ['o','l','l','e','h']",
        },
        {
            "title": "Valid Parentheses",
            "statement": "Given a string s containing just the characters '(', ')', '{', '}', '[' and ']', determine if the input string is valid.\n\nA string is valid if:\n  1. Open brackets must be closed by the same type of brackets.\n  2. Open brackets must be closed in the correct order.",
        },
        {
            "title": "Merge Sorted Arrays",
            "statement": "You are given two integer arrays nums1 and nums2, sorted in non-decreasing order, and two integers m and n representing the number of elements in nums1 and nums2 respectively.\n\nMerge nums1 and nums2 into a single array sorted in non-decreasing order.",
        },
        {
            "title": "Contains Duplicate",
            "statement": "Given an integer array nums, return True if any value appears at least twice in the array, and return False if every element is distinct.\n\nExample:\n  nums = [1,2,3,1] -> True\n  nums = [1,2,3,4] -> False",
        },
        {
            "title": "Maximum Subarray (Kadane)",
            "statement": "Given an integer array nums, find the subarray with the largest sum, and return its sum.\n\nExample:\n  nums = [-2,1,-3,4,-1,2,1,-5,4]\n  Output: 6  (subarray [4,-1,2,1])",
        },
        {
            "title": "First Unique Character",
            "statement": "Given a string s, find the first non-repeating character and return its index. If it does not exist, return -1.\n\nExample:\n  s = 'leetcode' -> 0\n  s = 'aabb'     -> -1",
        },
        {
            "title": "Climbing Stairs",
            "statement": "You are climbing a staircase. It takes n steps to reach the top. Each time you can either climb 1 or 2 steps. In how many distinct ways can you climb to the top?\n\nExample:\n  n = 3 -> 3 ways (1+1+1, 1+2, 2+1)",
        },
    ],
    "medium": [
        {
            "title": "3 Sum",
            "statement": "Given an integer array nums, return all the triplets [nums[i], nums[j], nums[k]] such that i != j, i != k, j != k, and nums[i] + nums[j] + nums[k] == 0.\n\nExample:\n  nums = [-1,0,1,2,-1,-4]\n  Output: [[-1,-1,2],[-1,0,1]]",
        },
        {
            "title": "Longest Substring Without Repeating Characters",
            "statement": "Given a string s, find the length of the longest substring without repeating characters.\n\nExample:\n  s = 'abcabcbb' -> 3 ('abc')",
        },
        {
            "title": "Group Anagrams",
            "statement": "Given an array of strings strs, group the anagrams together. You can return the answer in any order.\n\nExample:\n  strs = ['eat','tea','tan','ate','nat','bat']\n  Output: [['bat'],['nat','tan'],['ate','eat','tea']]",
        },
        {
            "title": "Search in Rotated Sorted Array",
            "statement": "There is an integer array nums sorted in ascending order (with distinct values) that is possibly rotated at an unknown pivot. Given an integer target, return the index of target if it is in nums, or -1 if it is not.\n\nExample:\n  nums = [4,5,6,7,0,1,2], target = 0 -> 4",
        },
        {
            "title": "Maximum Product Subarray",
            "statement": "Given an integer array nums, find a subarray that has the largest product, and return the product.\n\nExample:\n  nums = [2,3,-2,4] -> 6 (subarray [2,3])",
        },
        {
            "title": "Find All Duplicates in an Array",
            "statement": "Given an integer array nums of length n where all integers are in the range [1, n] and each integer appears once or twice, return an array of all the integers that appear twice.\n\nExample:\n  nums = [4,3,2,7,8,2,3,1] -> [2,3]",
        },
        {
            "title": "Kth Largest Element in an Array",
            "statement": "Given an integer array nums and an integer k, return the kth largest element in the array (without sorting).\n\nExample:\n  nums = [3,2,1,5,6,4], k = 2 -> 5",
        },
        {
            "title": "Coin Change",
            "statement": "You are given an integer array coins representing coins of different denominations and an integer amount representing a total amount of money. Return the fewest number of coins needed to make up that amount.\n\nExample:\n  coins = [1,2,5], amount = 11 -> 3 (5+5+1)",
        },
        {
            "title": "LRU Cache",
            "statement": "Design a data structure that follows the constraints of a Least Recently Used (LRU) cache. Implement the LRUCache class with get(key) and put(key, value) in O(1) average time.\n\nExample:\n  LRUCache(2); put(1,1); put(2,2); get(1) -> 1; put(3,3) -> evicts key 2",
        },
        {
            "title": "Word Search",
            "statement": "Given an m x n grid of characters board and a string word, return True if word exists in the grid. The word can be constructed from letters of sequentially adjacent cells (horizontally or vertically).\n\nExample:\n  board = [['A','B','C','E'],['S','F','C','S'],['A','D','E','E']], word = 'ABCCED' -> True",
        },
    ],
}


def load_scores():
    if os.path.exists(SCORES_FILE):
        try:
            with open(SCORES_FILE, "r") as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            return {"rounds": [], "total_solved": 0, "total_attempted": 0}
    return {"rounds": [], "total_solved": 0, "total_attempted": 0}


def save_scores(scores):
    os.makedirs(os.path.dirname(SCORES_FILE), exist_ok=True)
    with open(SCORES_FILE, "w") as f:
        json.dump(scores, f, indent=2)


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def print_header(title):
    width = 60
    print("=" * width)
    print(title.center(width))
    print("=" * width)


def countdown_timer(seconds):
    import threading

    stop = threading.Event()

    def timer_thread():
        remaining = seconds
        while remaining > 0 and not stop.is_set():
            mins, secs = divmod(remaining, 60)
            print(
                f"\r⏱  Time left: {mins:02d}:{secs:02d}  (press Enter to finish early)",
                end="",
                flush=True,
            )
            time.sleep(1)
            remaining -= 1
        if not stop.is_set():
            print("\n\n⏰  TIME'S UP!")
        stop.set()

    t = threading.Thread(target=timer_thread, daemon=True)
    t.start()
    input()
    stop.set()
    print()


def run_round():
    clear_screen()
    print_header("CODING ROUND SIMULATOR")
    print()

    easy_problem = random.choice(PROBLEM_BANK["easy"])
    medium_problem = random.choice(PROBLEM_BANK["medium"])

    print("ROUND STARTED! (45 minutes)")
    print("-" * 60)

    for idx, (diff, prob) in enumerate(
        [("Easy", easy_problem), ("Medium", medium_problem)], 1
    ):
        print(f"\n{'─' * 60}")
        print(f"Problem {idx} [{diff}]: {prob['title']}")
        print(f"{'─' * 60}")
        print(prob["statement"])
        print()

    print("=" * 60)
    print("Open your editor and start coding!")
    print("Press Enter when you are finished (or when time runs out).")
    print("=" * 60)

    countdown_timer(ROUND_TIME)

    results = []
    for idx, (diff, prob) in enumerate(
        [("Easy", easy_problem), ("Medium", medium_problem)], 1
    ):
        print(f"\nProblem {idx} ({prob['title']}):")
        while True:
            ans = input("  Did you solve it? (y/n): ").strip().lower()
            if ans in ("y", "n"):
                break
            print("  Please enter 'y' or 'n'.")
        solved = ans == "y"
        results.append({"title": prob["title"], "difficulty": diff, "solved": solved})

    solved_count = sum(1 for r in results if r["solved"])
    total_count = len(results)

    scores = load_scores()
    scores["rounds"].append(
        {
            "round": len(scores["rounds"]) + 1,
            "problems": results,
            "solved": solved_count,
            "total": total_count,
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
        }
    )
    scores["total_solved"] += solved_count
    scores["total_attempted"] += total_count
    save_scores(scores)

    print()
    print_header("ROUND COMPLETE")
    print(f"Solved: {solved_count}/{total_count}")
    print(f"Overall: {scores['total_solved']}/{scores['total_attempted']}")
    if scores["total_attempted"] > 0:
        pct = scores["total_solved"] / scores["total_attempted"] * 100
        print(f"Overall Success Rate: {pct:.1f}%")
    print()


def show_stats():
    scores = load_scores()
    if not scores["rounds"]:
        print("No rounds played yet.")
        return

    print_header("MOCK CODING ROUND STATS")
    print(f"Total Rounds: {len(scores['rounds'])}")
    print(f"Total Solved: {scores['total_solved']}/{scores['total_attempted']}")
    if scores["total_attempted"] > 0:
        pct = scores["total_solved"] / scores["total_attempted"] * 100
        print(f"Success Rate: {pct:.1f}%")
    print()

    print(f"{'Round':<7} {'Date':<20} {'Solved':<8} {'Problems':<30}")
    print("-" * 65)
    for r in scores["rounds"]:
        titles = ", ".join(p["title"][:14] for p in r.get("problems", []))
        date = r.get("timestamp", "unknown")[:16]
        print(
            f"#{r['round']:<5} {date:<20} {r['solved']}/{r['total']:<5} {titles:<30}"
        )
    print()


def main():
    while True:
        clear_screen()
        print_header("CODING ROUND SIMULATOR")
        print("1. Start a new round")
        print("2. View stats")
        print("3. Exit")
        print()
        choice = input("Choose (1/2/3): ").strip()

        if choice == "1":
            run_round()
            input("Press Enter to continue...")
        elif choice == "2":
            show_stats()
            input("Press Enter to continue...")
        elif choice == "3":
            print("Goodbye! Keep practicing.")
            break
        else:
            print("Invalid choice.")
            time.sleep(1)


if __name__ == "__main__":
    main()
