# Backtracking - 8 Essential Problems (Python)

# 1. Subsets (LeetCode 78)
def subsets(nums):
    result = []
    def backtrack(start, path):
        result.append(path[:])
        for i in range(start, len(nums)):
            path.append(nums[i])
            backtrack(i + 1, path)
            path.pop()
    backtrack(0, [])
    return result

# 2. Permutations (LeetCode 46)
def permute(nums):
    result = []
    def backtrack(path):
        if len(path) == len(nums):
            result.append(path[:])
            return
        for num in nums:
            if num in path:
                continue
            path.append(num)
            backtrack(path)
            path.pop()
    backtrack([])
    return result

# 3. Combination Sum (LeetCode 39)
def combination_sum(candidates, target):
    result = []
    def backtrack(start, path, remaining):
        if remaining == 0:
            result.append(path[:])
            return
        for i in range(start, len(candidates)):
            if candidates[i] > remaining:
                continue
            path.append(candidates[i])
            backtrack(i, path, remaining - candidates[i])
            path.pop()
    backtrack(0, [], target)
    return result

# 4. N-Queens (LeetCode 51)
def solve_n_queens(n):
    result = []
    board = ['.' * n for _ in range(n)]
    def is_safe(row, col):
        for i in range(row):
            if board[i][col] == 'Q':
                return False
        for i, j in zip(range(row-1,-1,-1), range(col-1,-1,-1)):
            if board[i][j] == 'Q':
                return False
        for i, j in zip(range(row-1,-1,-1), range(col+1,n)):
            if board[i][j] == 'Q':
                return False
        return True
    def backtrack(row):
        if row == n:
            result.append(board[:])
            return
        for col in range(n):
            if is_safe(row, col):
                board[row] = board[row][:col] + 'Q' + board[row][col+1:]
                backtrack(row + 1)
                board[row] = board[row][:col] + '.' + board[row][col+1:]
    backtrack(0)
    return result

# 5. Word Search (LeetCode 79)
def exist(board, word):
    rows, cols = len(board), len(board[0])
    def backtrack(row, col, idx):
        if idx == len(word):
            return True
        if row < 0 or row >= rows or col < 0 or col >= cols or board[row][col] != word[idx]:
            return False
        temp = board[row][col]
        board[row][col] = '#'
        found = any(backtrack(row+dr, col+dc, idx+1) for dr, dc in [(0,1),(0,-1),(1,0),(-1,0)])
        board[row][col] = temp
        return found
    return any(backtrack(i, j, 0) for i in range(rows) for j in range(cols) if board[i][j] == word[0])

# 6. Palindrome Partitioning (LeetCode 131)
def partition(s):
    result = []
    def backtrack(start, path):
        if start == len(s):
            result.append(path[:])
            return
        for end in range(start + 1, len(s) + 1):
            if s[start:end] == s[start:end][::-1]:
                path.append(s[start:end])
                backtrack(end, path)
                path.pop()
    backtrack(0, [])
    return result

# 7. Letter Combinations (LeetCode 17)
def letter_combinations(digits):
    if not digits:
        return []
    mapping = {'2':'abc','3':'def','4':'ghi','5':'jkl','6':'mno','7':'pqrs','8':'tuv','9':'wxyz'}
    result = []
    def backtrack(idx, path):
        if idx == len(digits):
            result.append(''.join(path))
            return
        for char in mapping[digits[idx]]:
            path.append(char)
            backtrack(idx + 1, path)
            path.pop()
    backtrack(0, [])
    return result

# 8. Generate Parentheses (LeetCode 22)
def generate_parenthesis(n):
    result = []
    def backtrack(path, open_count, close_count):
        if len(path) == 2 * n:
            result.append(''.join(path))
            return
        if open_count < n:
            path.append('(')
            backtrack(path, open_count + 1, close_count)
            path.pop()
        if close_count < open_count:
            path.append(')')
            backtrack(path, open_count, close_count + 1)
            path.pop()
    backtrack([], 0, 0)
    return result

# Test
if __name__ == "__main__":
    print("Subsets:", subsets([1,2,3]))
    print("Permutations:", permute([1,2,3]))
    print("Combination Sum:", combination_sum([2,3,6,7], 7))
    print("N-Queens:", len(solve_n_queens(4)))
    print("Generate Parentheses:", generate_parenthesis(3))
    print("Letter Combinations:", letter_combinations("23"))
