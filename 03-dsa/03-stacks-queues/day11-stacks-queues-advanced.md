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

---

## Part 3: Interview Questions (30 minutes)

### Q1: What is monotonic stack?
**Answer:** Stack where elements maintain monotonic (increasing/decreasing) order.

### Q2: When to use monotonic stack?
**Answer:** Next greater/smaller element problems, sliding window maximum.

### Q3: How to implement BFS?
**Answer:** Use queue to visit nodes level by level.

### Q4: BFS vs DFS?
**Answer:** BFS: level order, shortest path. DFS: depth first, uses stack/recursion.

### Q5: How to count islands?
**Answer:** Use DFS/BFS to mark visited cells.

---

## Part 4: Daily Practice (30 minutes)

### Today's Problems
```
1. Next Greater Element (Medium) ✅
2. Largest Rectangle in Histogram (Hard) ✅
3. Trapping Rain Water (Hard) ✅
4. Implement BFS (Medium) ✅
5. Number of Islands (Medium) ✅
```

### Tomorrow's Preview
```
Day 12: Week 2 Review + Mock
- Review all problems
- Solve 5 mixed problems
- Mock interview
```

---

## Summary

```
Today's Topics:
- Monotonic stack
- BFS traversal
- 5 problems solved

Key Takeaways:
- Use monotonic stack for next greater/smaller
- Use queue for BFS
- Use DFS for connected components
```
