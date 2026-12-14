# Day 11 — Stacks & Queues Advanced

---

## Learning Objectives
- Master advanced stack/queue problems
- Learn monotonic stack pattern
- Learn BFS with queue
- Practice with 5 problems

---

## Part 1: Monotonic Stack (1 hour)

### What is Monotonic Stack?
```
Stack where elements are in monotonic order

Monotonic Increasing:
[1, 3, 5, 7]

Monotonic Decreasing:
[7, 5, 3, 1]
```

### When to Use Monotonic Stack
```
- Next greater/smaller element
- Sliding window maximum/minimum
- Largest rectangle in histogram
- Trapping rain water
```

### Template
```python
def next_greater_element(nums):
    n = len(nums)
    result = [-1] * n
    stack = []
    
    for i in range(n):
        while stack and nums[i] > nums[stack[-1]]:
            j = stack.pop()
            result[j] = nums[i]
        
        stack.append(i)
    
    return result
```

---

## Part 2: Problem Solving (3 hours)

### Problem 1: Next Greater Element
```
Find next greater element for each element.

Input: nums = [4, 5, 2, 25]
Output: [5, 25, 25, -1]
```

**Solution O(n)**
```python
def next_greater_element(nums):
    n = len(nums)
    result = [-1] * n
    stack = []
    
    for i in range(n):
        while stack and nums[i] > nums[stack[-1]]:
            j = stack.pop()
            result[j] = nums[i]
        
        stack.append(i)
    
    return result

# Test
print(next_greater_element([4, 5, 2, 25]))  # [5, 25, 25, -1]
```

### Problem 2: Largest Rectangle in Histogram
```
Find largest rectangle area in histogram.

Input: heights = [2, 1, 5, 6, 2, 3]
Output: 10 (5 × 2)
```

**Solution O(n)**
```python
def largest_rectangle_area(heights):
    stack = [-1]
    max_area = 0
    
    for i in range(len(heights)):
        while stack[-1] != -1 and heights[i] < heights[stack[-1]]:
            height = heights[stack.pop()]
            width = i - stack[-1] - 1
            max_area = max(max_area, height * width)
        
        stack.append(i)
    
    while stack[-1] != -1:
        height = heights[stack.pop()]
        width = len(heights) - stack[-1] - 1
        max_area = max(max_area, height * width)
    
    return max_area

# Test
print(largest_rectangle_area([2, 1, 5, 6, 2, 3]))  # 10
```

### Problem 3: Trapping Rain Water
```
Calculate water trapped between bars.

Input: height = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]
Output: 6
```

**Solution O(n)**
```python
def trap(height):
    if not height:
        return 0
    
    stack = []
    water = 0
    
    for i in range(len(height)):
        while stack and height[i] > height[stack[-1]]:
            bottom = stack.pop()
            
            if not stack:
                break
            
            width = i - stack[-1] - 1
            h = min(height[i], height[stack[-1]]) - height[bottom]
            water += width * h
        
        stack.append(i)
    
    return water

# Test
print(trap([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]))  # 6
```

### Problem 4: Implement BFS
```
Implement BFS traversal on graph.

Input: Graph with nodes 0-5
Output: Level order traversal
```

**Solution O(V + E)**
```python
from collections import deque

def bfs(graph, start):
    visited = set()
    queue = deque([start])
    visited.add(start)
    result = []
    
    while queue:
        node = queue.popleft()
        result.append(node)
        
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    
    return result

# Test
graph = {
    0: [1, 2],
    1: [0, 3, 4],
    2: [0, 4],
    3: [1],
    4: [1, 2],
    5: []
}
print(bfs(graph, 0))  # [0, 1, 2, 3, 4]
```

### Problem 5: Number of Islands
```
Count number of islands in grid.

Input: grid = [
  ["1","1","1","1","0"],
  ["1","1","0","1","0"],
  ["1","1","0","0","0"],
  ["0","0","0","0","0"]
]
Output: 1
```

**Solution O(m × n)**
```python
def num_islands(grid):
    if not grid:
        return 0
    
    count = 0
    
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if grid[i][j] == '1':
                dfs(grid, i, j)
                count += 1
    
    return count

def dfs(grid, i, j):
    if i < 0 or i >= len(grid) or j < 0 or j >= len(grid[0]) or grid[i][j] != '1':
        return
    
    grid[i][j] = '0'
    
    dfs(grid, i + 1, j)
    dfs(grid, i - 1, j)
    dfs(grid, i, j + 1)
    dfs(grid, i, j - 1)

# Test
grid = [
    ["1","1","1","1","0"],
    ["1","1","0","1","0"],
    ["1","1","0","0","0"],
    ["0","0","0","0","0"]
]
print(num_islands(grid))  # 1
```

### Problem 6: Online Stock Span
```
Return span of stock price (consecutive days <= today).

Input: [100, 80, 60, 70, 60, 75, 85]
Output: [1, 1, 1, 2, 1, 4, 6]
```

**Solution O(n) — monotonic stack**
```python
def stock_span(prices):
    result = []
    stack = []  # (price, span)
    for p in prices:
        span = 1
        while stack and stack[-1][0] <= p:
            span += stack.pop()[1]
        stack.append((p, span))
        result.append(span)
    return result

print(stock_span([100, 80, 60, 70, 60, 75, 85]))  # [1,1,1,2,1,4,6]
```

### Problem 7: Simplify Path
```
Canonicalize a Unix-style absolute path.

Input: path = "/a/./b/../../c/"
Output: "/c"
```

**Solution O(n)**
```python
def simplify_path(path):
    stack = []
    for part in path.split('/'):
        if part == '..':
            if stack:
                stack.pop()
        elif part and part != '.':
            stack.append(part)
    return '/' + '/'.join(stack)

print(simplify_path("/a/./b/../../c/"))  # "/c"
```

### Problem 8: Valid Parenthesis String (with wildcard *)
```
Check if parentheses string with * (can be empty/(/)) is valid.

Input: s = "(*))"
Output: True
```

**Solution O(n)**
```python
def check_valid_string(s):
    low = high = 0
    for c in s:
        low += 1 if c == '(' else -1
        high += 1 if c != ')' else -1
        if high < 0:
            return False
        low = max(low, 0)
    return low == 0

print(check_valid_string("(*))"))  # True
```

---

## Part 3: Common Mistakes to Avoid

```python
# ❌ Mistake 1: Off-by-one in histogram width
width = i - stack[-1] - 1   # after pop, stack[-1] is left boundary

# ❌ Mistake 2: Histogram not handling end-of-array bars
# Must drain remaining stack after the loop

# ❌ Mistake 3: In trap water, breaking when stack has 1 element
if not stack:      # <-- after pop, no left boundary
    break

# ❌ Mistake 4: BFS marking visited at pop instead of push
# Mark visited when adding to queue (otherwise duplicates enqueue)

# ❌ Mistake 5: Array as stack is fine; array as queue (pop(0)) is O(n)
```

---

## Part 4: Interview Questions (30 minutes)

### Q1: What is monotonic stack?
**Answer:** Stack where elements maintain monotonic (increasing/decreasing) order. Enables next-greater/smaller element queries in O(n).

### Q2: When to use monotonic stack?
**Answer:** Next greater/smaller element, sliding window max/min, largest rectangle in histogram, trapping rain water, stock span.

### Q3: How to implement BFS?
**Answer:** Use a queue; mark node visited when enqueued; process level by level. O(V+E).

### Q4: BFS vs DFS?
**Answer:** BFS: level-order, shortest path (unweighted), uses queue. DFS: depth-first, uses stack/recursion, good for connectivity.

### Q5: How to count islands?
**Answer:** Iterate grid; on first '1', DFS/BFS to mark entire connected component, increment count.

### Q6: What is the largest rectangle in histogram approach?
**Answer:** Maintain a monotonic increasing stack of indices. When a shorter bar appears, pop and compute area using the popped bar as the limiting height.

### Q7: How does the monotonic stack achieve O(n) for next-greater-element?
**Answer:** Each element is pushed once and popped once, so total operations are O(n) despite the while loop.

### Q8: BFS space complexity?
**Answer:** O(width) — max nodes in a level. For dense graphs O(V).

### Q9: How do you find shortest path with BFS in a grid?
**Answer:** Use BFS from start, track distance in a 2D array or store (r,c,dist); first time you reach destination is the shortest (unweighted edges).

### Q10: What real-world scenario uses a monotonic stack?
**Answer:** Stock-price span (daily), finding nearest larger element, histogram area — anything needing "next greater" in linear time.

---

## Part 5: 20+ Practice Problems

```
Monotonic Stack:
1. Next greater element I (LC 496)
2. Next greater element II (LC 503)
3. Daily temperatures (LC 739)
4. Stock span (LC 901)
5. Largest rectangle in histogram (LC 84)
6. Maximal rectangle (LC 85)
7. Trapping rain water (LC 42)
8. Sum of subarray minimums (LC 907)
9. Remove duplicate letters (LC 316)
10. Asteroid collision (LC 735)

Queue/BFS:
11. Number of islands (LC 200)
12. Rotting oranges (LC 994)
13. Walls and gates (LC 286)
14. Open the lock (LC 752)
15. Binary tree level order (LC 102)
16. Shortest path in binary matrix (LC 1091)
17. Course schedule (LC 207)
18. 01 matrix (LC 542)
19. Rotten oranges / flood fill
20. Sliding window maximum (LC 239)
```

---

## Summary

```
Today's Topics:
- Monotonic stack
- BFS traversal
- 8 problems solved
- Common mistakes + templates

Key Takeaways:
- Use monotonic stack for next greater/smaller
- Use queue for BFS
- Use DFS for connected components
- Each stack element pushed/popped once → O(n)
- Mark visited on enqueue in BFS
```
