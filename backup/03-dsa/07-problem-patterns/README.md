# Problem Solving Patterns — DSA

---

## Learning Objectives
- Master common problem solving patterns
- Learn when to apply each pattern
- Practice with real interview problems

---

## 1. Two Pointer Pattern

### When to Use
```
- Sorted array/string
- Pair problems
- Palindrome problems
```

### Template
```python
def two_pointer(arr, target):
    left = 0
    right = len(arr) - 1
    
    while left < right:
        current = arr[left] + arr[right]
        
        if current == target:
            return [left, right]
        elif current < target:
            left += 1
        else:
            right -= 1
    
    return [-1, -1]
```

### Problems
- Two Sum II
- Valid Palindrome
- Remove Duplicates
- Container With Most Water

---

## 2. Sliding Window Pattern

### When to Use
```
- Subarray/substring problems
- Fixed size window
- Variable size window
```

### Template
```python
def sliding_window(arr, k):
    window_sum = sum(arr[:k])
    max_sum = window_sum
    
    for i in range(k, len(arr)):
        window_sum = window_sum - arr[i - k] + arr[i]
        max_sum = max(max_sum, window_sum)
    
    return max_sum
```

### Problems
- Maximum Sum Subarray
- Longest Substring Without Repeating
- Minimum Window Substring
- Sliding Window Maximum

---

## 3. Fast & Slow Pointer Pattern

### When to Use
```
- Linked list cycle
- Find middle element
- Palindrome in linked list
```

### Template
```python
def has_cycle(head):
    slow = head
    fast = head
    
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        
        if slow == fast:
            return True
    
    return False
```

### Problems
- Linked List Cycle
- Middle of Linked List
- Happy Number
- Palindrome Linked List

---

## 4. Merge Intervals Pattern

### When to Use
```
- Overlapping intervals
- Insert interval
- Merge intervals
```

### Template
```python
def merge_intervals(intervals):
    intervals.sort(key=lambda x: x[0])
    merged = [intervals[0]]
    
    for current in intervals[1:]:
        if merged[-1][1] >= current[0]:
            merged[-1][1] = max(merged[-1][1], current[1])
        else:
            merged.append(current)
    
    return merged
```

### Problems
- Merge Intervals
- Insert Interval
- Non-overlapping Intervals
- Meeting Rooms II

---

## 5. Tree BFS Pattern

### When to Use
```
- Level order traversal
- Find minimum depth
- Binary tree right side view
```

### Template
```python
from collections import deque

def tree_bfs(root):
    if not root:
        return []
    
    result = []
    queue = deque([root])
    
    while queue:
        level = []
        
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.val)
            
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        
        result.append(level)
    
    return result
```

### Problems
- Binary Tree Level Order Traversal
- Minimum Depth of Binary Tree
- Binary Tree Right Side View
- Zigzag Level Order

---

## 6. Tree DFS Pattern

### When to Use
```
- Path problems
- Diameter problems
- Serialize/Deserialize
```

### Template
```python
def tree_dfs(root):
    if not root:
        return 0
    
    left = tree_dfs(root.left)
    right = tree_dfs(root.right)
    
    return max(left, right) + 1
```

### Problems
- Maximum Depth of Binary Tree
- Diameter of Binary Tree
- Path Sum
- Lowest Common Ancestor

---

## 7. Backtracking Pattern

### When to Use
```
- Permutation problems
- Combination problems
- Subset problems
```

### Template
```python
def backtrack(path, options):
    if not options:
        result.append(path[:])
        return
    
    for i in range(len(options)):
        path.append(options[i])
        backtrack(path, options[:i] + options[i+1:])
        path.pop()
```

### Problems
- Permutations
- Combinations
- Subsets
- N-Queens

---

## 8. Binary Search Pattern

### When to Use
```
- Sorted array
- Search space reduction
- Find minimum/maximum
```

### Template
```python
def binary_search(arr, target):
    left = 0
    right = len(arr) - 1
    
    while left <= right:
        mid = (left + right) // 2
        
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    
    return -1
```

### Problems
- Binary Search
- Search Insert Position
- Find Minimum in Rotated Sorted Array
- Search in Rotated Sorted Array

---

## 9. Dynamic Programming Pattern

### When to Use
```
- Optimization problems
- Counting problems
- Decision problems
```

### Template
```python
def dp(n):
    dp = [0] * (n + 1)
    dp[0] = 0
    dp[1] = 1
    
    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]
    
    return dp[n]
```

### Problems
- Fibonacci
- Climbing Stairs
- Coin Change
- Longest Common Subsequence

---

## 10. Pattern Summary

| Pattern | Use Case |
|---------|----------|
| Two Pointer | Sorted array, pairs |
| Sliding Window | Subarray/substring |
| Fast & Slow | Linked list cycle |
| Merge Intervals | Overlapping intervals |
| Tree BFS | Level order |
| Tree DFS | Path problems |
| Backtracking | Permutation/combination |
| Binary Search | Sorted array |
| Dynamic Programming | Optimization |

---

## 11. Interview Tips

### Before Coding
```
1. Understand the problem
2. Ask clarifying questions
3. Identify the pattern
4. Discuss approach
5. Analyze complexity
```

### While Coding
```
1. Start with brute force
2. Optimize step by step
3. Write clean code
4. Test with examples
5. Handle edge cases
```

### After Coding
```
1. Test with examples
2. Analyze time/space complexity
3. Discuss improvements
4. Handle follow-up questions
```

---

## 12. Summary

| Pattern | Key Idea |
|---------|----------|
| Two Pointer | Move from both ends |
| Sliding Window | Maintain a window |
| Fast & Slow | Two speeds |
| Merge Intervals | Sort and merge |
| Tree BFS | Level by level |
| Tree DFS | Go deep |
| Backtracking | Try all options |
| Binary Search | Divide and conquer |
| DP | Store subproblems |
