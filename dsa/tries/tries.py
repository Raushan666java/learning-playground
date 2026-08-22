# Tries - 5 Essential Problems (Python)

class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False

# 1. Implement Trie (LeetCode 208)
class Trie:
    def __init__(self):
        self.root = TrieNode()
    def insert(self, word):
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end = True
    def search(self, word):
        node = self.root
        for char in word:
            if char not in node.children:
                return False
            node = node.children[char]
        return node.is_end
    def startsWith(self, prefix):
        node = self.root
        for char in prefix:
            if char not in node.children:
                return False
            node = node.children[char]
        return True

# 2. Design Add and Search Words (LeetCode 211)
class WordDictionary:
    def __init__(self):
        self.root = TrieNode()
    def addWord(self, word):
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end = True
    def search(self, word):
        def dfs(node, idx):
            if idx == len(word):
                return node.is_end
            if word[idx] == '.':
                for child in node.children.values():
                    if dfs(child, idx + 1):
                        return True
                return False
            if word[idx] not in node.children:
                return False
            return dfs(node.children[word[idx]], idx + 1)
        return dfs(self.root, 0)

# 3. Longest Common Prefix (LeetCode 14)
def longest_common_prefix(strs):
    if not strs:
        return ""
    prefix = strs[0]
    for s in strs[1:]:
        while not s.startswith(prefix):
            prefix = prefix[:-1]
            if not prefix:
                return ""
    return prefix

# 4. Implement Trie Prefix Tree (LeetCode 208)
# Already implemented above

# 5. Map Sum Pairs (LeetCode 677)
class MapSum:
    def __init__(self):
        self.map = {}
        self trie = TrieNode()
    def insert(self, key, val):
        self.map[key] = val
        node = self.trie
        for char in key:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
    def sum(self, prefix):
        node = self.trie
        for char in prefix:
            if char not in node.children:
                return 0
            node = node.children[char]
        def dfs(node):
            total = 0
            for key, child in node.children.items():
                total += dfs(child)
            return total + sum(self.map.get(k, 0) for k in self.map if k.startswith(prefix))
        return dfs(node)

# Test
if __name__ == "__main__":
    trie = Trie()
    trie.insert("apple")
    print("Search apple:", trie.search("apple"))
    print("Search app:", trie.search("app"))
    print("Starts with app:", trie.startsWith("app"))
    
    wd = WordDictionary()
    wd.addWord("bad")
    wd.addWord("dad")
    wd.addWord("mad")
    print("Search .ad:", wd.search(".ad"))
    print("Search b..:", wd.search("b.."))
    
    print("Longest Prefix:", longest_common_prefix(["flower","flow","flight"]))
