// Pattern: Trie with Wildcard Search
// Problem: Design Add and Search Words Data Structure (LeetCode 211)
// Time: O(n) add, O(26^m) worst-case search with dots, Space: O(Σ n * 26)

class WordNode {
    children: (WordNode | null)[] = new Array(26).fill(null)
    isEnd: boolean = false
}

class WordDictionary {
    private root: WordNode = new WordNode()

    private _idx(ch: string): number { return ch.charCodeAt(0) - 97 }

    addWord(word: string): void {
        let node = this.root
        for (const ch of word) {
            const i = this._idx(ch)
            if (!node.children[i]) node.children[i] = new WordNode()
            node = node.children[i]!
        }
        node.isEnd = true
    }

    search(word: string): boolean {
        return this._dfs(this.root, word, 0)
    }

    private _dfs(node: WordNode | null, word: string, i: number): boolean {
        if (!node) return false
        if (i === word.length) return node.isEnd
        const ch = word[i]
        if (ch === '.') {
            for (const child of node.children) {
                if (this._dfs(child, word, i + 1)) return true
            }
            return false
        }
        return this._dfs(node.children[this._idx(ch)], word, i + 1)
    }
}

const wd = new WordDictionary()
wd.addWord("bad")
wd.addWord("dad")
wd.addWord("mad")
console.log(wd.search("pad")) // false
console.log(wd.search("bad")) // true
console.log(wd.search(".ad")) // true
console.log(wd.search("b..")) // true
