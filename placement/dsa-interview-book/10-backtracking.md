## Chapter 9: Backtracking

### 9.1 Theory
Backtracking is exhaustive search with pruning: **choose → explore → un-choose**. Every backtracking problem is this exact shape; the only variation is what "choose" means (pick a number, place a queen, try a character) and what the pruning condition is.

**Company signal:** N-Queens, Sudoku Solver, and Word Search are classic Hard-tier backtracking questions at Google and Microsoft. Combination Sum / Subsets / Permutations are more common Medium-tier across all companies.

### 9.2 Template
```python
def backtrack_template(choices):
    result = []
    def backtrack(path, remaining_choices):
        if is_solution(path):  # define per problem
            result.append(path[:])
            return
        for choice in remaining_choices:
            path.append(choice)              # choose
            backtrack(path, next_choices)     # explore
            path.pop()                        # un-choose
    backtrack([], choices)
    return result
```

### 9.3 Full Solutions

**Problem 135: Subsets**
```python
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
```
Time O(2^n), Space O(n). **Pattern:** at every index, either include it or not — record the path at every step of the recursion, not just at the leaves.

---

**Problem 136: Permutations**
```python
def permute(nums):
    result = []
    def backtrack(path, remaining):
        if not remaining:
            result.append(path[:])
            return
        for i in range(len(remaining)):
            backtrack(path + [remaining[i]], remaining[:i] + remaining[i+1:])
    backtrack([], nums)
    return result
```
Time O(n!), Space O(n).

---

**Problem 137: Combination Sum (reuse allowed)**
```python
def combination_sum(candidates, target):
    result = []
    def backtrack(start, path, remaining):
        if remaining == 0:
            result.append(path[:])
            return
        if remaining < 0:
            return
        for i in range(start, len(candidates)):
            path.append(candidates[i])
            backtrack(i, path, remaining - candidates[i])  # i (not i+1) allows reuse
            path.pop()
    backtrack(0, [], target)
    return result
```
Time O(2^target), Space O(target).

---

**Problem 138: N-Queens**
```python
def solve_n_queens(n):
    result = []
    cols, diag1, diag2 = set(), set(), set()
    board = [['.'] * n for _ in range(n)]

    def backtrack(row):
        if row == n:
            result.append([''.join(r) for r in board])
            return
        for col in range(n):
            if col in cols or (row - col) in diag1 or (row + col) in diag2:
                continue
            cols.add(col); diag1.add(row - col); diag2.add(row + col)
            board[row][col] = 'Q'
            backtrack(row + 1)
            cols.remove(col); diag1.remove(row - col); diag2.remove(row + col)
            board[row][col] = '.'

    backtrack(0)
    return result
```
Time O(n!), Space O(n²). **Pattern:** track occupied columns and both diagonals (row-col and row+col are constant along each diagonal direction) using sets for O(1) conflict checking.

---

**Problem 139: Word Search**
```python
def exist(board, word):
    rows, cols = len(board), len(board[0])
    def backtrack(r, c, i):
        if i == len(word): return True
        if r < 0 or r >= rows or c < 0 or c >= cols or board[r][c] != word[i]:
            return False
        temp, board[r][c] = board[r][c], '#'
        found = (backtrack(r+1,c,i+1) or backtrack(r-1,c,i+1) or
                 backtrack(r,c+1,i+1) or backtrack(r,c-1,i+1))
        board[r][c] = temp
        return found
    return any(backtrack(r, c, 0) for r in range(rows) for c in range(cols))
```
Time O(rows·cols·4^L), Space O(L). **Pattern:** backtracking on a grid — temporarily mark visited cells, restore on backtrack.

---

**Problem 140: Palindrome Partitioning**
```python
def partition(s):
    result = []
    def is_palindrome(sub):
        return sub == sub[::-1]
    def backtrack(start, path):
        if start == len(s):
            result.append(path[:])
            return
        for end in range(start + 1, len(s) + 1):
            if is_palindrome(s[start:end]):
                path.append(s[start:end])
                backtrack(end, path)
                path.pop()
    backtrack(0, [])
    return result
```
Time O(n·2^n) worst case, Space O(n).

### 9.4 Quick-Fire List
141. Generate Parentheses — backtrack with open/close counters, prune when close > open
142. Combination Sum II (no reuse, has duplicates) — sort + skip duplicate siblings at same level
143. Combinations (choose k from n) — same as subsets, prune by remaining length needed
144. Letter Combinations of a Phone Number — backtrack through digit-to-letter mapping
145. Restore IP Addresses — backtrack trying 1-3 digit segments, validate each
146. Sudoku Solver — backtrack cell by cell, prune via row/col/box constraint sets
147. Permutations II (with duplicates) — sort + skip duplicate at same recursion level
148. Partition to K Equal Sum Subsets — backtrack assigning numbers to k buckets with pruning

---
