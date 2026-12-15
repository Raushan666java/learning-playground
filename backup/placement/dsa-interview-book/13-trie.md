## Chapter 12: Trie (Prefix Tree)

### 12.1 Theory

A trie (prefix tree) is a tree-like data structure where each node represents a character, and paths from root to nodes represent prefixes. Use a trie for prefix-based lookups — autocomplete, "starts with," word dictionaries with wildcard search. The key advantage: lookups take O(L) time regardless of how many words are stored, because you follow the path character by character.

**Trie node structure:**
```python
class TrieNode:
    def __init__(self):
        self.children = {}    # char -> TrieNode
        self.is_end = False   # marks end of a complete word
```

Each node stores a dictionary of children (mapping characters to child nodes) and a boolean flag indicating whether this node completes a word. The root node is empty — it represents the start of all prefixes.

**When to use a trie:**
- **Autocomplete / prefix matching:** "find all words starting with prefix 'app'" — traverse the trie following 'a', 'p', 'p', then DFS from that node.
- **Word dictionary with wildcard search:** "does the word 'a.z' exist?" — branch on '.' (try all children), follow exact characters otherwise.
- **Longest common prefix of a set of strings:** insert all strings, then follow the single-child path from root until it branches.
- **XOR maximization:** use a binary trie (0/1 children) to find the number that maximizes XOR with a given number.
- **Spell checking / autocorrect:** insert dictionary words, check if typed words exist.

**Trie vs HashMap:**
| Operation | Trie | HashMap |
|---|---|---|
| Insert word | O(L) | O(L) |
| Search exact word | O(L) | O(L) average |
| Search by prefix | O(L) | O(N*L) scan all keys |
| Space | Shared prefixes | No sharing |

Tries win when prefix operations are common. HashMaps win for simple exact lookups with no prefix needs.

**Company signal:** Common at companies building search/autocomplete-adjacent products; also a favorite combined with backtracking (Word Search II) at Google.

### 12.2 Templates

```python
# ============ Trie Node ============
class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False

# ============ Insert ============
def trie_insert(root, word):
    node = root
    for ch in word:
        if ch not in node.children:
            node.children[ch] = TrieNode()
        node = node.children[ch]
    node.is_end = True

# ============ Search (exact word) ============
def trie_search(root, word):
    node = root
    for ch in word:
        if ch not in node.children:
            return False
        node = node.children[ch]
    return node.is_end

# ============ Starts With (prefix check) ============
def trie_starts_with(root, prefix):
    node = root
    for ch in prefix:
        if ch not in node.children:
            return False
        node = node.children[ch]
    return True

# ============ Wildcard Search (DFS branching) ============
def trie_wildcard_search(root, word):
    def dfs(node, index):
        if index == len(word):
            return node.is_end
        ch = word[index]
        if ch == '.':
            for child in node.children.values():
                if dfs(child, index + 1):
                    return True
            return False
        if ch not in node.children:
            return False
        return dfs(node.children[ch], index + 1)
    return dfs(root, 0)

# ============ Collect all words under a node ============
def trie_collect_words(node, prefix=""):
    words = []
    if node.is_end:
        words.append(prefix)
    for ch, child in sorted(node.children.items()):
        words.extend(trie_collect_words(child, prefix + ch))
    return words
```

### 12.3 Full Solutions

**Problem 185: Implement Trie (Prefix Tree)**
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
            if ch not in node.children:
                return None
            node = node.children[ch]
        return node
```
Insert/search/starts_with: O(L) time, Space O(total chars inserted). **Pattern:** three operations share the same traversal logic — follow the path character by character. `search` additionally checks `is_end`, `starts_with` does not.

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
        if ch not in node.children:
            return
        next_node = node.children[ch]
        path += ch
        if next_node.is_end:
            result.add(path)
        board[r][c] = '#'
        for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] != '#':
                dfs(nr, nc, next_node, path)
        board[r][c] = ch

    for r in range(rows):
        for c in range(cols):
            dfs(r, c, trie.root, "")
    return list(result)
```
Time O(rows * cols * 4^L) where L = max word length, Space O(total trie size). **Pattern:** combine backtracking's grid exploration with a trie to prune impossible paths early — dramatically faster than searching each word independently. The trie tells you immediately if continuing the current path is worthwhile.

---

**Problem 187: Design Add and Search Words (wildcard '.')**
```python
class WordDictionary:
    def __init__(self):
        self.root = TrieNode()

    def add_word(self, word):
        node = self.root
        for ch in word:
            node = node.children.setdefault(ch, TrieNode())
        node.is_end = True

    def search(self, word):
        def dfs(node, index):
            if index == len(word):
                return node.is_end
            ch = word[index]
            if ch == '.':
                for child in node.children.values():
                    if dfs(child, index + 1):
                        return True
                return False
            if ch not in node.children:
                return False
            return dfs(node.children[ch], index + 1)
        return dfs(self.root, 0)
```
Add word O(L), Search O(26^L) worst case for all dots, O(L) for no dots. **Pattern:** wildcard '.' branches into all children — DFS explores every possible character at that position. For words with few dots, this is still fast in practice.

---

**Problem 188: Replace Words**
```python
def replace_words(dictionary, sentence):
    trie = TrieNode()
    for root in dictionary:
        trie_insert(trie, root)

    def shortest_prefix(word):
        node = trie
        for i, ch in enumerate(word):
            if ch not in node.children:
                return word
            node = node.children[ch]
            if node.is_end:
                return word[:i + 1]
        return word

    return ' '.join(shortest_prefix(word) for word in sentence.split())
```
Time O(D*L + S) where D = dictionary words, L = avg root length, S = sentence length. Space O(D*L). **Pattern:** for each word in the sentence, find the shortest dictionary root that is a prefix of that word. The trie allows early termination as soon as we find a matching root.

---

**Problem 189: Maximum XOR of Two Numbers in an Array (Binary Trie)**
```python
class BinaryTrieNode:
    def __init__(self):
        self.children = {}
        self.val = None

def find_maximum_xor(nums):
    root = BinaryTrieNode()

    def insert(num):
        node = root
        for i in range(31, -1, -1):
            bit = (num >> i) & 1
            if bit not in node.children:
                node.children[bit] = BinaryTrieNode()
            node = node.children[bit]
        node.val = num

    def query(num):
        node = root
        for i in range(31, -1, -1):
            bit = (num >> i) & 1
            toggled = 1 - bit
            if toggled in node.children:
                node = node.children[toggled]
            else:
                node = node.children[bit]
        return num ^ node.val

    for num in nums:
        insert(num)

    return max(query(num) for num in nums)
```
Time O(32 * n) = O(n), Space O(32 * n) = O(n). **Pattern:** binary trie stores numbers bit by bit (MSB first). To maximize XOR with a number, at each bit position, try to go to the opposite bit (if it exists). This greedy traversal on the trie finds the number that gives maximum XOR.

### 12.4 Quick-Fire List
190. Longest Word in Dictionary — DFS/BFS on trie, track path length, prefer longer paths with valid prefixes
191. Map Sum Pairs — trie with values at end nodes, sum all values matching a prefix
192. Top K Frequent Words — trie + frequency tracking, or simpler: bucket sort + heap
193. Palindrome Pairs — store reversed words in a trie, find complementary prefixes
194. Word Search II (alternative: prune trie by removing leaf nodes after finding words) — reduces repeated DFS work
195. Stream of Characters — reverse-insert characters into trie, check from newest to oldest

---

**Problem 190: Longest Word in Dictionary**
```python
def longest_word(words):
    trie = TrieNode()
    for w in words:
        trie_insert(trie, w)

    result = ""

    def dfs(node, path):
        nonlocal result
        for ch, child in node.children.items():
            if child.is_end:
                if len(path + ch) > len(result):
                    result = path + ch
                dfs(child, path + ch)

    dfs(trie, "")
    return result
```
Time O(total chars), Space O(total chars). **Pattern:** DFS from the root, but only follow children that have `is_end = True` (meaning they form a complete word). The longest path from root through end-marked nodes gives the answer. Prefer lexicographically smaller characters for ties.

---

**Problem 191: Map Sum Pairs**
```python
class MapSum:
    def __init__(self):
        self.root = TrieNode()
        self.values = {}

    def insert(self, key, val):
        diff = val - self.values.get(key, 0)
        self.values[key] = val
        node = self.root
        for ch in key:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
            node.val = node.val if hasattr(node, 'val') and node.val else 0
            node.val += diff
```
Time O(L) per insert, Space O(total chars). **Pattern:** store cumulative sums in trie nodes. On insert, compute the difference from the old value and propagate it down the trie. Each node stores the sum of all values with that prefix.

---

**Problem 192: Stream of Characters (reverse trie)**
```python
class StreamChecker:
    def __init__(self, words):
        self.trie = TrieNode()
        self.stream = []
        for word in words:
            node = self.trie
            for ch in reversed(word):
                if ch not in node.children:
                    node.children[ch] = TrieNode()
                node = node.children[ch]
            node.is_end = True

    def query(self, letter):
        self.stream.append(letter)
        node = self.trie
        for ch in reversed(self.stream):
            if ch in node.children:
                node = node.children[ch]
                if node.is_end:
                    return True
            else:
                break
        return False
```
Query O(L) where L = stream length, Space O(total chars). **Pattern:** insert words REVERSED into the trie. When querying, check from the newest character backward — the first path that reaches an `is_end` node means a suffix match.

---

### 12.5 Edge Cases

- **Empty string:** inserting "" should set the root as `is_end = True`. Searching "" returns True if it was inserted.
- **Single character words:** `insert("a")`, `search("a")` should work. `starts_with("a")` returns True, `starts_with("b")` returns False.
- **Prefix is the word itself:** `starts_with("app")` should return True after inserting "apple".
- **Overlapping prefixes:** inserting "app", "apple", "application" — all share the path a-p-p. The trie correctly handles this via branching at 'l' and 'i'.
- **Case sensitivity:** tries are case-sensitive by default. "Apple" and "apple" are different paths.
- **Wildcard matching with all dots:** `search("...")` on a 3-letter dictionary degenerates to trying all 3-letter words — worst case O(26^3).
- **Binary trie with negative numbers:** Python integers can be negative. For XOR problems, treat numbers as 32-bit signed — use bit masking if needed.

### 12.6 Common Mistakes

1. **Forgetting to mark `is_end = True` after insert.** Without this flag, `search("app")` would return True even if only "apple" was inserted (since the path exists). The flag distinguishes "path exists" from "word exists."
2. **Not using `setdefault` in insert.** `node.children[ch] = TrieNode()` overwrites existing children. Use `node.children.setdefault(ch, TrieNode())` or check `if ch not in node.children` first.
3. **Wildcard DFS without early termination.** In Word Dictionary search, return True as soon as ANY branch succeeds — don't explore all branches after finding a match.
4. **Not pruning the trie in Word Search II.** After finding a word, set `next_node.is_end = False` and remove the node if it has no children. This avoids finding the same word multiple times.
5. **Confusing prefix search with exact search.** `starts_with` should NOT check `is_end` — a prefix can exist without being a complete word.
6. **Binary trie bit order.** Always start from the most significant bit (bit 31 for 32-bit integers) to ensure the trie structure aligns with numerical magnitude.
7. **Memory overhead for small dictionaries.** Tries use more memory than hashmaps for small word sets due to node overhead. Mention this trade-off in interviews.

### 12.7 Mock Interview Tips

- **Draw the trie for a small example.** Before coding, draw the trie for ["app", "apple", "bat"]. This helps you and the interviewer verify the structure.
- **State the node structure clearly.** "Each node has a dictionary of children mapping characters to nodes, and a boolean is_end flag." This shows you understand the fundamental building block.
- **Explain why trie over hashmap.** "For prefix operations, a trie is O(L) per query regardless of dictionary size. A hashmap would require scanning all keys."
- **For wildcard problems,** explain the branching: "When I hit a '.', I try all 26 children. When I hit a specific character, I follow that single path."
- **Mention space optimization.** "I could use an array of size 26 instead of a dict for children, but dict saves space for sparse nodes."
- **For follow-ups,** be ready to discuss: "How would you support deletion?" (remove nodes, clean up empty parents), "How would you handle very large dictionaries?" (disk-backed trie, compressed trie).

### 12.8 Trie Variants and Advanced Topics

**Compressed Trie (Radix Tree):**
- Merge nodes that have only one child into a single edge with a string label.
- Reduces space from O(total chars) to O(number of distinct prefixes).
- Used in: IP routing tables, suffix trees.

**Suffix Trie:**
- Insert ALL suffixes of a string into the trie.
- Enables O(m) substring search (where m = pattern length) after O(n^2) preprocessing.
- Can be compressed into a Suffix Tree for O(n) construction.

**Binary Trie (for XOR problems):**
- Each node has at most 2 children (0 and 1).
- Insert numbers bit by bit (MSB first).
- To find max XOR with x: at each bit, try to go to the opposite bit of x.
- Used in: Maximum XOR of Two Numbers, XOR subarray problems.

**Trie with DFS for combinatorial problems:**
- Word Search II combines trie + backtracking on a grid.
- The trie prunes the search space by eliminating impossible prefixes early.
- Without the trie, you'd search for each word independently — O(k * rows * cols * 4^L).

**Aho-Corasick (multi-pattern matching):**
- Extension of trie with failure links (similar to KMP's failure function).
- Finds ALL occurrences of multiple patterns in a text simultaneously.
- Time: O(n + m + z) where n = text length, m = total pattern length, z = number of matches.
- Used in: virus scanners, plagiarism detection, search engines.

**Trie vs HashMap for Autocomplete:**
| Factor | Trie | HashMap |
|---|---|---|
| Prefix search | O(L) — follow path | O(N*L) — scan all keys |
| Space | Shared prefixes | No sharing |
| Implementation | More complex | Simpler |
| Best for | Many prefix queries | Few prefix queries, many exact lookups |
