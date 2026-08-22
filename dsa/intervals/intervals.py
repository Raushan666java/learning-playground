# Intervals - 8 Essential Problems (Python)

# 1. Merge Intervals (LeetCode 56)
def merge(intervals):
    intervals.sort(key=lambda x: x[0])
    merged = [intervals[0]]
    for start, end in intervals[1:]:
        if start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged

# 2. Insert Interval (LeetCode 57)
def insert(intervals, new_interval):
    result = []
    i = 0
    while i < len(intervals) and intervals[i][1] < new_interval[0]:
        result.append(intervals[i])
        i += 1
    while i < len(intervals) and intervals[i][0] <= new_interval[1]:
        new_interval[0] = min(new_interval[0], intervals[i][0])
        new_interval[1] = max(new_interval[1], intervals[i][1])
        i += 1
    result.append(new_interval)
    while i < len(intervals):
        result.append(intervals[i])
        i += 1
    return result

# 3. Non-overlapping Intervals (LeetCode 435)
def erase_overlap_intervals(intervals):
    intervals.sort(key=lambda x: x[1])
    count = 0
    end = float('-inf')
    for s, e in intervals:
        if s >= end:
            end = e
        else:
            count += 1
    return count

# 4. Meeting Rooms (LeetCode 252)
def can_attend_meetings(intervals):
    intervals.sort()
    for i in range(1, len(intervals)):
        if intervals[i][0] < intervals[i-1][1]:
            return False
    return True

# 5. Meeting Rooms II (LeetCode 253)
import heapq
def min_meeting_rooms(intervals):
    intervals.sort()
    heap = []
    for start, end in intervals:
        if heap and heap[0] <= start:
            heapq.heapreplace(heap, end)
        else:
            heapq.heappush(heap, end)
    return len(heap)

# 6. Minimum Platforms (GFG)
def min_platforms(arrivals, departures):
    arr = sorted(zip(arrivals, departures))
    platform_needed = max_platform = 0
    heap = []
    for a, d in arr:
        while heap and heap[0] < a:
            heapq.heappop(heap)
            platform_needed -= 1
        heapq.heappush(heap, d)
        platform_needed += 1
        max_platform = max(max_platform, platform_needed)
    return max_platform

# 7. Interval List Intersections (LeetCode 986)
def interval_intersection(first_list, second_list):
    result = []
    i = j = 0
    while i < len(first_list) and j < len(second_list):
        lo = max(first_list[i][0], second_list[j][0])
        hi = min(first_list[i][1], second_list[j][1])
        if lo <= hi:
            result.append([lo, hi])
        if first_list[i][1] < second_list[j][1]:
            i += 1
        else:
            j += 1
    return result

# 8. Employee Free Time (LeetCode 759)
def employee_free_time(schedule):
    intervals = []
    for emp in schedule:
        intervals.extend(emp)
    intervals.sort()
    merged = [intervals[0]]
    for s, e in intervals[1:]:
        if s <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], e)
        else:
            merged.append([s, e])
    result = []
    for i in range(1, len(merged)):
        result.append([merged[i-1][1], merged[i][0]])
    return result

# Test
if __name__ == "__main__":
    print("Merge:", merge([[1,3],[2,6],[8,10],[15,18]]))
    print("Insert:", insert([[1,3],[6,9]], [2,5]))
    print("Erase Overlap:", erase_overlap_intervals([[1,2],[2,3],[3,4],[1,3]]))
    print("Can Attend:", can_attend_meetings([[0,30],[5,10],[15,20]]))
    print("Min Rooms:", min_meeting_rooms([[0,30],[5,10],[15,20]]))
    print("Intersection:", interval_intersection([[0,2],[5,10],[13,23],[24,25]], [[1,5],[8,12],[15,24],[25,26]]))
