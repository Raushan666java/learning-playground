# Heaps - 8 Essential Problems (Python)
import heapq
from collections import Counter

# 1. Kth Largest Element (LeetCode 215)
def find_kth_largest(nums, k):
    return heapq.nlargest(k, nums)[-1]

# 2. Top K Frequent Elements (LeetCode 347)
def top_k_frequent(nums, k):
    count = Counter(nums)
    return heapq.nlargest(k, count.keys(), key=count.get)

# 3. K Closest Points to Origin (LeetCode 973)
def k_closest(points, k):
    return heapq.nsmallest(k, points, key=lambda p: p[0]**2 + p[1]**2)

# 4. Last Stone Weight (LeetCode 1046)
def last_stone_weight(stones):
    stones = [-s for s in stones]
    heapq.heapify(stones)
    while len(stones) > 1:
        first = -heapq.heappop(stones)
        second = -heapq.heappop(stones)
        if first != second:
            heapq.heappush(stones, -(first - second))
    return -stones[0] if stones else 0

# 5. Kth Largest in Stream (LeetCode 703)
class KthLargest:
    def __init__(self, k, nums):
        self.pool = nums
        heapq.heapify(self.pool)
        self.k = k
        while len(self.pool) > k:
            heapq.heappop(self.pool)
    def add(self, val):
        if len(self.pool) < self.k:
            heapq.heappush(self.pool, val)
        elif val > self.pool[0]:
            heapq.heapreplace(self.pool, val)
        return self.pool[0]

# 6. Find Median from Data Stream (LeetCode 295)
class MedianFinder:
    def __init__(self):
        self.lo = []
        self.hi = []
    def addNum(self, num):
        heapq.heappush(self.lo, -num)
        heapq.heappush(self.hi, -heapq.heappop(self.lo))
        if len(self.hi) > len(self.lo):
            heapq.heappush(self.lo, -heapq.heappop(self.hi))
    def findMedian(self):
        if len(self.lo) > len(self.hi):
            return -self.lo[0]
        return (-self.lo[0] + self.hi[0]) / 2

# 7. Merge K Sorted Lists (LeetCode 23)
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def merge_k_lists(lists):
    heap = []
    for i, l in enumerate(lists):
        if l:
            heapq.heappush(heap, (l.val, i, l))
    dummy = ListNode(0)
    curr = dummy
    while heap:
        val, i, node = heapq.heappop(heap)
        curr.next = node
        curr = curr.next
        if node.next:
            heapq.heappush(heap, (node.next.val, i, node.next))
    return dummy.next

# 8. Task Scheduler (LeetCode 621)
def least_interval(tasks, n):
    freq = Counter(tasks)
    max_freq = max(freq.values())
    max_count = sum(1 for v in freq.values() if v == max_freq)
    return max(len(tasks), (max_freq - 1) * (n + 1) + max_count)

# Test
if __name__ == "__main__":
    print("Kth Largest:", find_kth_largest([3,2,1,5,6,4], 2))
    print("Top K:", top_k_frequent([1,1,1,2,2,3], 2))
    print("K Closest:", k_closest([[3,3],[5,-1],[-2,4]], 2))
    print("Last Stone:", last_stone_weight([2,7,4,1,8,1]))
    print("Task Scheduler:", least_interval(["A","A","A","B","B","B"], 2))
