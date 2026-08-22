# Stacks & Queues - 10 Essential Problems (Python)

# 1. Valid Parentheses (LeetCode 20)
def is_valid(s):
    stack = []
    mapping = {')': '(', '}': '{', ']': '['}
    for char in s:
        if char in mapping:
            if not stack or stack[-1] != mapping[char]:
                return False
            stack.pop()
        else:
            stack.append(char)
    return not stack

# 2. Min Stack (LeetCode 155)
class MinStack:
    def __init__(self):
        self.stack = []
        self.min_stack = []
    
    def push(self, val):
        self.stack.append(val)
        val = min(val, self.min_stack[-1] if self.min_stack else val)
        self.min_stack.append(val)
    
    def pop(self):
        self.stack.pop()
        self.min_stack.pop()
    
    def top(self):
        return self.stack[-1]
    
    def get_min(self):
        return self.min_stack[-1]

# 3. Daily Temperatures (LeetCode 739)
def daily_temperatures(temperatures):
    n = len(temperatures)
    result = [0] * n
    stack = []
    for i, temp in enumerate(temperatures):
        while stack and temperatures[stack[-1]] < temp:
            idx = stack.pop()
            result[idx] = i - idx
        stack.append(i)
    return result

# 4. Largest Rectangle in Histogram (LeetCode 84)
def largest_rectangle_area(heights):
    stack = [-1]
    max_area = 0
    for i, h in enumerate(heights):
        while stack[-1] != -1 and heights[stack[-1]] > h:
            height = heights[stack.pop()]
            width = i - stack[-1] - 1
            max_area = max(max_area, height * width)
        stack.append(i)
    
    while stack[-1] != -1:
        height = heights[stack.pop()]
        width = len(heights) - stack[-1] - 1
        max_area = max(max_area, height * width)
    
    return max_area

# 5. Implement Queue using Stacks (LeetCode 232)
class MyQueue:
    def __init__(self):
        self.s1 = []
        self.s2 = []
    
    def push(self, x):
        self.s1.append(x)
    
    def pop(self):
        self.peek()
        return self.s2.pop()
    
    def peek(self):
        if not self.s2:
            while self.s1:
                self.s2.append(self.s1.pop())
        return self.s2[-1]
    
    def empty(self):
        return not self.s1 and not self.s2

# 6. Implement Stack using Queues (LeetCode 225)
class MyStack:
    def __init__(self):
        self.q = []
    
    def push(self, x):
        self.q.append(x)
        for _ in range(len(self.q) - 1):
            self.q.append(self.q.pop(0))
    
    def pop(self):
        return self.q.pop(0)
    
    def top(self):
        return self.q[0]
    
    def empty(self):
        return not self.q

# 7. Next Greater Element II (LeetCode 503)
def next_greater_elements(nums):
    n = len(nums)
    result = [-1] * n
    stack = []
    for i in range(2 * n):
        while stack and nums[stack[-1]] < nums[i % n]:
            result[stack.pop()] = nums[i % n]
        if i < n:
            stack.append(i)
    return result

# 8. Online Stock Span (LeetCode 901)
class StockSpanner:
    def __init__(self):
        self.stack = []
    
    def next(self, price):
        span = 1
        while self.stack and self.stack[-1][0] <= price:
            span += self.stack.pop()[1]
        self.stack.append((price, span))
        return span

# 9. Remove Duplicate Letters (LeetCode 316)
def remove_duplicate_letters(s):
    stack = []
    seen = set()
    last = {c: i for i, c in enumerate(s)}
    
    for i, c in enumerate(s):
        if c not in seen:
            while stack and c < stack[-1] and i < last[stack[-1]]:
                seen.discard(stack.pop())
            seen.add(c)
            stack.append(c)
    
    return ''.join(stack)

# 10. Sliding Window Maximum (LeetCode 239)
from collections import deque
def max_sliding_window(nums, k):
    result = []
    dq = deque()
    
    for i, num in enumerate(nums):
        while dq and dq[0] < i - k + 1:
            dq.popleft()
        while dq and nums[dq[-1]] < num:
            dq.pop()
        dq.append(i)
        if i >= k - 1:
            result.append(nums[dq[0]])
    
    return result

# Test
if __name__ == "__main__":
    print("Valid Parentheses:", is_valid("()[]{}"))
    print("Daily Temperatures:", daily_temperatures([73,74,75,71,69,72,76,73]))
    print("Largest Rectangle:", largest_rectangle_area([2,1,5,6,2,3]))
    print("Next Greater:", next_greater_elements([1,2,1]))
    print("Sliding Max:", max_sliding_window([1,3,-1,-3,5,3,6,7], 3))
