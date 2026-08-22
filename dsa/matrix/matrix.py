# Matrix - 8 Essential Problems (Python)

# 1. Rotate Image (LeetCode 48)
def rotate(matrix):
    n = len(matrix)
    for i in range(n):
        for j in range(i + 1, n):
            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
    for row in matrix:
        row.reverse()

# 2. Spiral Matrix (LeetCode 54)
def spiral_order(matrix):
    result = []
    while matrix:
        result += matrix.pop(0)
        if matrix and matrix[0]:
            for row in matrix:
                result.append(row.pop())
        if matrix:
            result += matrix.pop()[::-1]
        if matrix and matrix[0]:
            for row in matrix[::-1]:
                result.append(row.pop(0))
    return result

# 3. Set Matrix Zeroes (LeetCode 73)
def set_zeroes(matrix):
    rows, cols = len(matrix), len(matrix[0])
    first_row = any(matrix[0][j] == 0 for j in range(cols))
    first_col = any(matrix[i][0] == 0 for i in range(rows))
    for i in range(1, rows):
        for j in range(1, cols):
            if matrix[i][j] == 0:
                matrix[i][0] = 0
                matrix[0][j] = 0
    for i in range(1, rows):
        for j in range(1, cols):
            if matrix[i][0] == 0 or matrix[0][j] == 0:
                matrix[i][j] = 0
    if first_row:
        for j in range(cols):
            matrix[0][j] = 0
    if first_col:
        for i in range(rows):
            matrix[i][0] = 0

# 4. Word Search (LeetCode 79)
def exist(board, word):
    rows, cols = len(board), len(board[0])
    def backtrack(r, c, idx):
        if idx == len(word):
            return True
        if r < 0 or r >= rows or c < 0 or c >= cols or board[r][c] != word[idx]:
            return False
        temp = board[r][c]
        board[r][c] = '#'
        found = any(backtrack(r+dr, c+dc, idx+1) for dr, dc in [(0,1),(0,-1),(1,0),(-1,0)])
        board[r][c] = temp
        return found
    return any(backtrack(i, j, 0) for i in range(rows) for j in range(cols) if board[i][j] == word[0])

# 5. Search a 2D Matrix (LeetCode 74)
def search_matrix(matrix, target):
    if not matrix:
        return False
    rows, cols = len(matrix), len(matrix[0])
    lo, hi = 0, rows * cols - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        val = matrix[mid // cols][mid % cols]
        if val == target:
            return True
        elif val < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return False

# 6. Game of Life (LeetCode 289)
def game_of_life(board):
    rows, cols = len(board), len(board[0])
    for i in range(rows):
        for j in range(cols):
            neighbors = sum(
                board[i+di][j+dj] % 2
                for di in [-1, 0, 1]
                for dj in [-1, 0, 1]
                if 0 <= i+di < rows and 0 <= j+dj < cols
                and (di, dj) != (0, 0)
            )
            if board[i][j] == 1 and (neighbors < 2 or neighbors > 3):
                board[i][j] = 3
            elif board[i][j] == 0 and neighbors == 3:
                board[i][j] = 2
    for i in range(rows):
        for j in range(cols):
            board[i][j] = 2 if board[i][j] == 2 else 1 if board[i][j] in [1, 3] else 0

# 7. Maximal Rectangle (LeetCode 85)
def maximal_rectangle(matrix):
    if not matrix:
        return 0
    rows, cols = len(matrix), len(matrix[0])
    heights = [0] * cols
    max_area = 0
    for i in range(rows):
        for j in range(cols):
            heights[j] = heights[j] + 1 if matrix[i][j] == '1' else 0
        stack = [-1]
        for j, h in enumerate(heights + [0]):
            while stack[-1] != -1 and heights[stack[-1]] > h:
                height = heights[stack.pop()]
                width = j - stack[-1] - 1
                max_area = max(max_area, height * width)
            stack.append(j)
    return max_area

# 8. Minimum Path Sum (LeetCode 64)
def min_path_sum(grid):
    rows, cols = len(grid), len(grid[0])
    for i in range(rows):
        for j in range(cols):
            if i == 0 and j == 0:
                continue
            elif i == 0:
                grid[i][j] += grid[i][j-1]
            elif j == 0:
                grid[i][j] += grid[i-1][j]
            else:
                grid[i][j] += min(grid[i-1][j], grid[i][j-1])
    return grid[-1][-1]

# Test
if __name__ == "__main__":
    m1 = [[1,2,3],[4,5,6],[7,8,9]]
    rotate(m1)
    print("Rotate:", m1)
    print("Spiral:", spiral_order([[1,2,3],[4,5,6],[7,8,9]]))
    print("Search:", search_matrix([[1,3,5,7],[10,11,16,20],[23,30,34,60]], 3))
    print("Min Path Sum:", min_path_sum([[1,3,1],[1,5,1],[4,2,1]]))
