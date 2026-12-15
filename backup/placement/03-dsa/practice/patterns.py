"""
DSA Pattern Practice — 8 Core Patterns
Solve each with the 3-pass method (Understand → Pattern Match → Code)
"""

# === 1. Sliding Window ===
def max_sum_subarray(arr, k):
    """Find max sum of any contiguous subarray of size k"""
    # TODO: Use sliding window
    pass

# === 2. Two Pointers ===
def two_sum_sorted(arr, target):
    """Find two numbers in sorted array that sum to target"""
    # TODO: Use two pointers (left, right)
    pass

# === 3. Fast & Slow Pointers ===
def has_cycle(head):
    """Detect cycle in linked list"""
    # TODO: Use Floyd's cycle detection
    pass

# === 4. Binary Search ===
def binary_search(arr, target):
    """Find target in sorted array"""
    # TODO: Implement binary search
    pass

# === 5. BFS ===
def bfs_shortest_path(graph, start, end):
    """Find shortest path in unweighted graph"""
    # TODO: Use queue + visited set
    pass

# === 6. DFS ===
def dfs_has_path(graph, start, end):
    """Check if path exists between start and end"""
    # TODO: Use stack or recursion
    pass

# === 7. Dynamic Programming ===
def fibonacci(n):
    """Return nth fibonacci number"""
    # TODO: Use DP (tabulation or memoization)
    pass

# === 8. Backtracking ===
def generate_permutations(nums):
    """Generate all permutations of input array"""
    # TODO: Use backtracking
    pass

# === Tests ===
if __name__ == "__main__":
    assert max_sum_subarray([1, 3, -1, -3, 5, 3, 6, 7], 3) == 16
    assert two_sum_sorted([1, 2, 3, 4, 5], 9) == (3, 4)
    assert binary_search([1, 3, 5, 7, 9], 7) == 3
    assert fibonacci(10) == 55
    print("All tests passed!")
