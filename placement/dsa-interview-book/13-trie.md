## Chapter 12: Trie (Prefix Tree)

### 12.1 Theory
Use a trie for prefix-based lookups — autocomplete, "starts with," word dictionaries with wildcard search. Each node is a dict of children plus an end-of-word flag.

**Company signal:** Common at companies building search/autocomplete-adjacent products; also a favorite combined with backtracking (Word Search II) at Google.

### 12.2 Full Solutions

**Problem 185: Implement Trie**
```python
class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False

class Trie:
    def __init__(self):
        self.root = TrieNode()
    def insert(self, word):
        node = self.root
        for ch in word:
            node = node.children.setdefault(ch, TrieNode())
        node.is_end = True
    def search(self, word):
        node = self._find(word)
        return node is not None and node.is_end
    def starts_with(self, prefix):
        return self._find(prefix) is not None
    def _find(self, word):
        node = self.root
        for ch in word:
            if ch not in node.children: return None
            node = node.children[ch]
        return node
```
Insert/search O(L), Space O(total chars inserted).

---

**Problem 186: Word Search II (Trie + Backtracking)**
```python
def find_words(board, words):
    trie = Trie()
    for w in words:
        trie.insert(w)

    rows, cols = len(board), len(board[0])
    result = set()

    def dfs(r, c, node, path):
        ch = board[r][c]
        if ch not in node.children: return
        next_node = node.children[ch]
        path += ch
        if next_node.is_end:
            result.add(path)
        board[r][c] = '#'
        for dr, dc in [(1,0),(-1,0),(0,1),(0,-1)]:
            nr, nc = r+dr, c+dc
            if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] != '#':
                dfs(nr, nc, next_node, path)
        board[r][c] = ch

    for r in range(rows):
        for c in range(cols):
            dfs(r, c, trie.root, "")
    return list(result)
```
Time O(rows·cols·4^L), Space O(total trie size). **Pattern:** combine backtracking's grid exploration with a trie to prune impossible paths early — dramatically faster than searching each word independently.

### 12.3 Quick-Fire List
187. Design Add and Search Words (wildcard '.') — trie + DFS branching on wildcard
188. Replace Words — trie of roots, find shortest matching prefix per word
189. Maximum XOR of Two Numbers in an Array — binary trie over bit representations

---
