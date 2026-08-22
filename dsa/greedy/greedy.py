# Greedy - 8 Essential Problems (Python)

# 1. Jump Game (LeetCode 55)
def can_jump(nums):
    max_reach = 0
    for i, num in enumerate(nums):
        if i > max_reach:
            return False
        max_reach = max(max_reach, i + num)
    return True

# 2. Jump Game II (LeetCode 45)
def jump(nums):
    jumps = 0
    current_end = 0
    farthest = 0
    for i in range(len(nums) - 1):
        farthest = max(farthest, i + nums[i])
        if i == current_end:
            jumps += 1
            current_end = farthest
    return jumps

# 3. Gas Station (LeetCode 134)
def can_complete_circuit(gas, cost):
    total_tank = 0
    current_tank = 0
    start = 0
    for i in range(len(gas)):
        diff = gas[i] - cost[i]
        total_tank += diff
        current_tank += diff
        if current_tank < 0:
            start = i + 1
            current_tank = 0
    return start if total_tank >= 0 else -1

# 4. Task Scheduler (LeetCode 621)
from collections import Counter
def least_interval(tasks, n):
    freq = Counter(tasks)
    max_freq = max(freq.values())
    max_count = sum(1 for v in freq.values() if v == max_freq)
    return max(len(tasks), (max_freq - 1) * (n + 1) + max_count)

# 5. Queue Reconstruction by Height (LeetCode 406)
def reconstruct_queue(people):
    people.sort(key=lambda x: (-x[0], x[1]))
    result = []
    for p in people:
        result.insert(p[1], p)
    return result

# 6. Assign Cookies (LeetCode 455)
def find_content_children(g, s):
    g.sort()
    s.sort()
    child = cookie = 0
    while child < len(g) and cookie < len(s):
        if s[cookie] >= g[child]:
            child += 1
        cookie += 1
    return child

# 7. Two City Scheduling (LeetCode 1029)
def two_city_sched_cost(costs):
    costs.sort(key=lambda x: x[0] - x[1])
    total = 0
    n = len(costs) // 2
    for i in range(n):
        total += costs[i][0]
    for i in range(n, 2 * n):
        total += costs[i][1]
    return total

# 8. Maximum Units on a Truck (LeetCode 1710)
def maximum_units(box_types, truck_size):
    box_types.sort(key=lambda x: x[1], reverse=True)
    total = 0
    for num_boxes, num_units in box_types:
        if truck_size <= 0:
            break
        take = min(num_boxes, truck_size)
        total += take * num_units
        truck_size -= take
    return total

# Test
if __name__ == "__main__":
    print("Can Jump:", can_jump([2,3,1,1,4]))
    print("Jump II:", jump([2,3,1,1,4]))
    print("Gas Station:", can_complete_circuit([1,2,3,4,5], [3,4,5,1,2]))
    print("Task Scheduler:", least_interval(["A","A","A","B","B","B"], 2))
    print("Content Children:", find_content_children([1,2,3], [1,1]))
    print("Max Units:", maximum_units([[1,3],[2,2],[3,1]], 4))
