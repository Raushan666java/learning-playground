# Graphs - 12 Essential Problems (Python)

from collections import defaultdict, deque

# 1. Number of Islands (LeetCode 200)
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
    for di, dj in [(0,1),(0,-1),(1,0),(-1,0)]:
        dfs(grid, i + di, j + dj)

# 2. Clone Graph (LeetCode 133)
class Node:
    def __init__(self, val=0, neighbors=None):
        self.val = val
        self.neighbors = neighbors if neighbors else []

def clone_graph(node):
    if not node:
        return None
    visited = {}
    def dfs(node):
        if node in visited:
            return visited[node]
        copy = Node(node.val)
        visited[node] = copy
        for neighbor in node.neighbors:
            copy.neighbors.append(dfs(neighbor))
        return copy
    return dfs(node)

# 3. Course Schedule (LeetCode 207) - Cycle Detection
def can_finish(num_courses, prerequisites):
    graph = defaultdict(list)
    indegree = [0] * num_courses
    for course, prereq in prerequisites:
        graph[prereq].append(course)
        indegree[course] += 1
    
    queue = deque([i for i in range(num_courses) if indegree[i] == 0])
    count = 0
    
    while queue:
        node = queue.popleft()
        count += 1
        for neighbor in graph[node]:
            indegree[neighbor] -= 1
            if indegree[neighbor] == 0:
                queue.append(neighbor)
    
    return count == num_courses

# 4. Course Schedule II (LeetCode 210)
def find_order(num_courses, prerequisites):
    graph = defaultdict(list)
    indegree = [0] * num_courses
    for course, prereq in prerequisites:
        graph[prereq].append(course)
        indegree[course] += 1
    
    queue = deque([i for i in range(num_courses) if indegree[i] == 0])
    order = []
    
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in graph[node]:
            indegree[neighbor] -= 1
            if indegree[neighbor] == 0:
                queue.append(neighbor)
    
    return order if len(order) == num_courses else []

# 5. Pacific Atlantic Water Flow (LeetCode 417)
def pacific_atlantic(heights):
    if not heights:
        return []
    rows, cols = len(heights), len(heights[0])
    pacific = set()
    atlantic = set()
    
    def dfs(r, c, visited, prev_height):
        if (r, c) in visited or r < 0 or r >= rows or c < 0 or c >= cols or heights[r][c] < prev_height:
            return
        visited.add((r, c))
        for dr, dc in [(0,1),(0,-1),(1,0),(-1,0)]:
            dfs(r + dr, c + dc, visited, heights[r][c])
    
    for i in range(rows):
        dfs(i, 0, pacific, heights[i][0])
        dfs(i, cols - 1, atlantic, heights[i][cols - 1])
    for j in range(cols):
        dfs(0, j, pacific, heights[0][j])
        dfs(rows - 1, j, atlantic, heights[rows - 1][j])
    
    return [[r, c] for r, c in pacific & atlantic]

# 6. Graph Valid Tree (LeetCode 261)
def valid_tree(n, edges):
    if len(edges) != n - 1:
        return False
    
    parent = list(range(n))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    
    for u, v in edges:
        pu, pv = find(u), find(v)
        if pu == pv:
            return False
        parent[pu] = pv
    
    return True

# 7. Number of Connected Components (LeetCode 323)
def count_components(n, edges):
    parent = list(range(n))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    
    for u, v in edges:
        parent[find(u)] = find(v)
    
    return len(set(find(i) for i in range(n)))

# 8. Redundant Connection (LeetCode 684)
def find_redundant_connection(edges):
    parent = list(range(len(edges) + 1))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    
    for u, v in edges:
        if find(u) == find(v):
            return [u, v]
        parent[find(u)] = find(v)
    return []

# 9. Word Ladder (LeetCode 127)
def ladder_length(begin_word, end_word, word_list):
    word_list = set(word_list)
    if end_word not in word_list:
        return 0
    
    queue = deque([(begin_word, 1)])
    visited = {begin_word}
    
    while queue:
        word, length = queue.popleft()
        for i in range(len(word)):
            for c in 'abcdefghijklmnopqrstuvwxyz':
                new_word = word[:i] + c + word[i+1:]
                if new_word == end_word:
                    return length + 1
                if new_word in word_list and new_word not in visited:
                    visited.add(new_word)
                    queue.append((new_word, length + 1))
    
    return 0

# 10. Flood Fill (LeetCode 733)
def flood_fill(image, sr, sc, new_color):
    rows, cols = len(image), len(image[0])
    old_color = image[sr][sc]
    if old_color == new_color:
        return image
    
    def dfs(r, c):
        if r < 0 or r >= rows or c < 0 or c >= cols or image[r][c] != old_color:
            return
        image[r][c] = new_color
        for dr, dc in [(0,1),(0,-1),(1,0),(-1,0)]:
            dfs(r + dr, c + dc)
    
    dfs(sr, sc)
    return image

# 11. Max Area of Island (LeetCode 695)
def max_area_of_island(grid):
    rows, cols = len(grid), len(grid[0])
    
    def dfs(r, c):
        if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] == 0:
            return 0
        grid[r][c] = 0
        area = 1
        for dr, dc in [(0,1),(0,-1),(1,0),(-1,0)]:
            area += dfs(r + dr, c + dc)
        return area
    
    return max(dfs(r, c) for r in range(rows) for c in range(cols) if grid[r][c] == 1)

# 12. Network Delay Time (LeetCode 743)
import heapq
def network_delay_time(times, n, k):
    graph = defaultdict(list)
    for u, v, w in times:
        graph[u].append((v, w))
    
    dist = {}
    min_heap = [(0, k)]
    
    while min_heap:
        d, node = heapq.heappop(min_heap)
        if node in dist:
            continue
        dist[node] = d
        for neighbor, weight in graph[node]:
            if neighbor not in dist:
                heapq.heappush(min_heap, (d + weight, neighbor))
    
    return max(dist.values()) if len(dist) == n else -1

# Test
if __name__ == "__main__":
    grid = [['1','1','0'],['1','1','0'],['0','0','1']]
    print("Islands:", num_islands(grid))
    print("Can Finish:", can_finish(2, [[1,0]]))
    print("Valid Tree:", valid_tree(5, [[0,1],[0,2],[0,3],[1,4]]))
    print("Word Ladder:", ladder_length("hit", "cog", ["hot","dot","dog","lot","log","cog"]))
