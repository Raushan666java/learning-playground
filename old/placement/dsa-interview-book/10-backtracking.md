## Chapter 9: Backtracking

### 9.1 Theory

Backtracking is exhaustive search with pruning: **choose -> explore -> un-choose**. Every backtracking problem is this exact shape; the only variation is what "choose" means (pick a number, place a queen, try a character) and what the pruning condition is. Think of it as a depth-first traversal of a decision tree where at each level you make one choice, recurse deeper, and then undo that choice to explore alternatives.

**The three-step loop:**
1. **Choose:** Add a candidate to the current path (append to list, place on board, etc.)
2. **Explore:** Recurse with the updated state to explore what happens after this choice.
3. **Un-choose:** Undo the choice (pop from list, remove from board, etc.) so the state is clean for the next iteration.

**Pruning:** The power of backtracking over brute force is pruning — returning early when a partial solution cannot lead to a valid result. Common pruning strategies:
- **Constraint pruning:** skip choices that violate a constraint (e.g., N-Queens diagonal check).
- **Sorted input pruning:** when the remaining target becomes negative, break (not just return) because all future candidates are >= current.
- **Duplicate pruning:** sort the input, then skip consecutive identical values at the same recursion level to avoid duplicate solutions.

**Decision tree shape:** every backtracking problem can be drawn as a tree where:
- Each node represents a partial solution (current path).
- Each branch represents one possible choice.
- Leaves represent complete solutions or pruned dead-ends.

**Complexity:** backtracking is inherently exponential — O(2^n) for subsets, O(n!) for permutations, O(n^n) for N-Queens without pruning. The goal is not to avoid exponential time (you cannot) but to prune enough branches to make the constant factor practical for interview-sized inputs (n <= 20 is typical).

**Company signal:** N-Queens, Sudoku Solver, and Word Search are classic Hard-tier backtracking questions at Google and Microsoft. Combination Sum / Subsets / Permutations are more common Medium-tier across all companies.

### 9.2 Template

```python
def backtrack_template(choices):
    result = []

    def backtrack(path, remaining_choices):
        if is_solution(path):  # define per problem
            result.append(path[:])  # always append a COPY
            return
        for i, choice in enumerate(remaining_choices):
            # Prune: skip if this choice leads to a dead end
            if not is_valid(choice, path):
                continue
            path.append(choice)                        # 1. choose
            backtrack(path, get_next_choices(i))       # 2. explore
            path.pop()                                 # 3. un-choose

    backtrack([], choices)
    return result

# Helper functions defined per problem:
def is_solution(path):
    """Return True when path is a complete valid solution."""
    pass

def is_valid(choice, path):
    """Return True if adding choice to path doesn't violate constraints."""
    pass

def get_next_choices(index):
    """Return the remaining choices after index."""
    pass
```

**Key implementation notes:**
- Always append a **copy** of `path` to `result` (use `path[:]` or `list(path)`), otherwise all results will reference the same mutated list.
- The `start` index parameter (used in Subsets/Combination) prevents revisiting earlier elements, which avoids permutations of the same combination.
- When input has duplicates, sort first and skip `nums[i] == nums[i-1]` at the same recursion level (same `start` value).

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
Time O(2^n), Space O(n) for recursion depth. **Pattern:** at every index, either include it or not — record the path at every step of the recursion, not just at the leaves, because every node in the decision tree is a valid subset.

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
            backtrack(path + [remaining[i]], remaining[:i] + remaining[i + 1:])

    backtrack([], nums)
    return result
```
Time O(n * n!), Space O(n) for recursion depth (excluding output). **Pattern:** at each step, choose any of the remaining elements. The key difference from Subsets is that order matters and every element is used exactly once.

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
Time O(2^target), Space O(target). **Pattern:** reuse is enabled by passing `i` (not `i + 1`) as the next start index. The `remaining < 0` check prunes branches that overshoot the target.

---

**Problem 138: Combination Sum II (no reuse, has duplicates)**
```python
def combination_sum_2(candidates, target):
    result = []
    candidates.sort()

    def backtrack(start, path, remaining):
        if remaining == 0:
            result.append(path[:])
            return
        for i in range(start, len(candidates)):
            if i > start and candidates[i] == candidates[i - 1]:
                continue  # skip duplicates at same level
            if candidates[i] > remaining:
                break  # sorted, so all further values are too large
            path.append(candidates[i])
            backtrack(i + 1, path, remaining - candidates[i])
            path.pop()

    backtrack(0, [], target)
    return result
```
Time O(2^n), Space O(n). **Pattern:** sort the input, then skip duplicate values at the same recursion level (same `start`). Use `break` instead of `return` when sorted values exceed the target.

---

**Problem 139: N-Queens**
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
            cols.add(col)
            diag1.add(row - col)
            diag2.add(row + col)
            board[row][col] = 'Q'
            backtrack(row + 1)
            cols.remove(col)
            diag1.remove(row - col)
            diag2.remove(row + col)
            board[row][col] = '.'

    backtrack(0)
    return result
```
Time O(n!), Space O(n^2) for the board. **Pattern:** track occupied columns and both diagonals (row-col and row+col are constant along each diagonal direction) using sets for O(1) conflict checking. Place queens row by row — only one queen per row.

---

**Problem 140: Word Search**
```python
def exist(board, word):
    rows, cols = len(board), len(board[0])

    def backtrack(r, c, i):
        if i == len(word):
            return True
        if r < 0 or r >= rows or c < 0 or c >= cols or board[r][c] != word[i]:
            return False
        temp, board[r][c] = board[r][c], '#'
        found = (backtrack(r + 1, c, i + 1) or backtrack(r - 1, c, i + 1) or
                 backtrack(r, c + 1, i + 1) or backtrack(r, c - 1, i + 1))
        board[r][c] = temp
        return found

    return any(backtrack(r, c, 0) for r in range(rows) for c in range(cols))
```
Time O(rows * cols * 4^L) where L = word length, Space O(L) for recursion depth. **Pattern:** backtracking on a grid — temporarily mark visited cells with '#', restore on backtrack. Try all 4 directions from each cell.

---

**Problem 141: Letter Combinations of a Phone Number**
```python
def letter_combinations(digits):
    if not digits:
        return []
    mapping = {
        '2': 'abc', '3': 'def', '4': 'ghi', '5': 'jkl',
        '6': 'mno', '7': 'pqrs', '8': 'tuv', '9': 'wxyz'
    }
    result = []

    def backtrack(index, path):
        if index == len(digits):
            result.append(''.join(path))
            return
        for ch in mapping[digits[index]]:
            path.append(ch)
            backtrack(index + 1, path)
            path.pop()

    backtrack(0, [])
    return result
```
Time O(4^n) where n = number of digits, Space O(n). **Pattern:** each digit maps to 3-4 letters. At each position, try all letters for that digit. This is a Cartesian product — total combinations = product of choices per digit.

---

**Problem 142: Sudoku Solver**
```python
def solve_sudoku(board):
    rows = [set() for _ in range(9)]
    cols = [set() for _ in range(9)]
    boxes = [set() for _ in range(9)]

    for r in range(9):
        for c in range(9):
            if board[r][c] != '.':
                val = board[r][c]
                rows[r].add(val)
                cols[c].add(val)
                boxes[(r // 3) * 3 + c // 3].add(val)

    def backtrack(r, c):
        if r == 9:
            return True
        if c == 9:
            return backtrack(r + 1, 0)
        if board[r][c] != '.':
            return backtrack(r, c + 1)
        box_id = (r // 3) * 3 + c // 3
        for num in '123456789':
            if num in rows[r] or num in cols[c] or num in boxes[box_id]:
                continue
            board[r][c] = num
            rows[r].add(num)
            cols[c].add(num)
            boxes[box_id].add(num)
            if backtrack(r, c + 1):
                return True
            board[r][c] = '.'
            rows[r].discard(num)
            cols[c].discard(num)
            boxes[box_id].discard(num)
        return False

    backtrack(0, 0)
```
Time O(9^(empty cells)) worst case, Space O(1) extra (modifying board in place). **Pattern:** try digits 1-9 in each empty cell, prune using row/column/box constraint sets. The constraint sets make validity checking O(1) instead of O(9) per cell.

---

**Problem 143: Palindrome Partitioning**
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
Time O(n * 2^n) worst case, Space O(n). **Pattern:** try every possible partition point. At each position, if the substring from start to end is a palindrome, include it and recurse from end.

### 9.4 Quick-Fire List
144. Generate Parentheses — backtrack with open/close counters, prune when close > open or open > n
145. Combinations (choose k from n) — same as subsets, prune by remaining length needed
146. Subsets II (with duplicates) — sort + skip duplicate siblings at same recursion level
147. Permutations II (with duplicates) — sort + use a used[] array to skip duplicate at same level
148. Restore IP Addresses — backtrack trying 1-3 digit segments, validate each (no leading zeros, 0-255)
149. Partition to K Equal Sum Subsets — backtrack assigning numbers to k buckets with pruning
150. Matchsticks to Square — partition into 4 equal-sum subsets, sort desc + backtrack
151. Expressive Words — check if each group in word can be stretched to match group in S
152. Flip Game II — backtrack over all "++" positions, flip and recurse

---

**Problem 144: Generate Parentheses**
```python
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
```
Time O(4^n / sqrt(n)) — the nth Catalan number, Space O(n). **Pattern:** two counters track open and close parentheses. We can add '(' if we haven't used all n opens. We can add ')' only if close < open (preventing invalid sequences like ")("). This is more efficient than generating all 2^(2n) sequences and filtering.

---

**Problem 145: Subsets II (with duplicates)**
```python
def subsets_with_dup(nums):
    result = []
    nums.sort()

    def backtrack(start, path):
        result.append(path[:])
        for i in range(start, len(nums)):
            if i > start and nums[i] == nums[i - 1]:
                continue
            path.append(nums[i])
            backtrack(i + 1, path)
            path.pop()

    backtrack(0, [])
    return result
```
Time O(2^n), Space O(n). **Pattern:** sort first, then skip `nums[i] == nums[i-1]` when `i > start` (same recursion level). This ensures each unique subset appears exactly once in the result.

---

**Problem 146: Permutations II (with duplicates)**
```python
def permute_unique(nums):
    result = []
    nums.sort()

    def backtrack(path, remaining):
        if not remaining:
            result.append(path[:])
            return
        for i in range(len(remaining)):
            if i > 0 and remaining[i] == remaining[i - 1]:
                continue
            path.append(remaining[i])
            backtrack(path, remaining[:i] + remaining[i + 1:])
            path.pop()

    backtrack([], nums)
    return result
```
Time O(n * n!), Space O(n). **Pattern:** sort the remaining list, then skip consecutive duplicates at the same recursion level. The `i > 0` check ensures we only skip when processing the same value at the same level, not when the same value appears later in a different branch.

---

### 9.5 Edge Cases

- **Empty input:** `subsets([])` should return `[[]]` (one empty subset), not `[]`. `permute([])` should return `[[]]`.
- **Single element:** all backtracking problems should handle n=1 gracefully — one solution exists.
- **All identical elements:** `combination_sum([1,1,1], 2)` should return `[[1,1]]` only once. Duplicate pruning is critical.
- **Target smaller than smallest element:** in Combination Sum, the loop should handle this without infinite recursion.
- **Board fully filled (Word Search):** when every cell is part of the word, backtracking explores the entire grid.
- **No valid solution:** backtracking should return an empty list, not None. Always initialize result as `[]`.
- **n=0 for N-Queens:** should return `[[]]` — zero queens means one empty board is valid.
- **Leading zeros in IP addresses:** "01.01.01.01" is invalid. Check `str(int(segment)) == segment`.

### 9.6 Common Mistakes

1. **Forgetting to un-choose.** If you append to `path` but never `pop()`, the path grows monotonically and every result will contain all elements. Always pair `append` with `pop`.
2. **Appending path instead of path[:].** `result.append(path)` stores a reference to the same list. When path mutates later, all stored results change. Always use `result.append(path[:])` or `result.append(list(path))`.
3. **Not sorting before duplicate pruning.** Duplicate skipping (`nums[i] == nums[i-1]`) only works if the input is sorted. Sort first.
4. **Using `return` instead of `break` in sorted Combination Sum.** When `candidates[i] > remaining` and the array is sorted, `return` skips valid combinations at deeper levels of the same branch. Use `break` to skip only the current loop iteration's remaining values.
5. **Wrong index start in Permutations vs Subsets.** Subsets use `start` to avoid re-picking earlier elements. Permutations do NOT use `start` because order matters and all elements are candidates at every step.
6. **Missing base case in recursive backtracking.** If your recursion has no base case (or the wrong one), you get infinite recursion or miss valid solutions.
7. **Modifying the board/input without restoring.** In Word Search, if you forget to restore `board[r][c]` after recursion, subsequent paths see the wrong board state.
8. **Off-by-one in range boundaries.** `range(start, len(nums))` vs `range(start + 1, len(nums))` — the difference between including and excluding the current index matters.

### 9.7 Mock Interview Tips

- **State the decision tree shape.** "At each step, I have k choices, and I'll explore each one recursively." This shows the interviewer you understand the structure.
- **Clarify duplicate handling early.** "Are there duplicates in the input? If so, I'll sort first and skip duplicates at the same level."
- **Draw a small example.** For N-Queens, draw a 4x4 board and trace placing Q at (0,0). For Combination Sum, trace the tree for `[2,3,6,7]` target=7.
- **Mention pruning explicitly.** "I can prune here because the sorted remaining values exceed the target." This shows algorithmic thinking beyond brute force.
- **State complexity before coding.** Backtracking is always exponential — state the exact bound (e.g., "O(2^n) for subsets, O(n!) for permutations").
- **For follow-ups:** "What if we need to count instead of list all solutions?" — change `result.append` to a counter increment. "What if the input is very large?" — discuss pruning effectiveness and whether DP is possible.
