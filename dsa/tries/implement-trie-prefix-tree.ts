// Pattern: Trie
// Problem: Implement Trie (Prefix Tree) (LeetCode 208)
// Time: O(n) per operation, Space: O(Σ n * alphabet size)

class TrieNode {
    children: (TrieNode | null)[] = new Array(26).fill(null)
    isEnd: boolean = false
}

class Trie {
    private root: TrieNode = new TrieNode()

    private _idx(ch: string): number { return ch.charCodeAt(0) - 97 }

    insert(word: string): void {
        let node = this.root
        for (const ch of word) {
            const i = this._idx(ch)
            if (!node.children[i]) node.children[i] = new TrieNode()
            node = node.children[i]!
        }
        node.isEnd = true
    }

    search(word: string): boolean {
        const node = this._traverse(word)
        return node !== null && node.isEnd
    }

    startsWith(prefix: string): boolean {
        return this._traverse(prefix) !== null
    }

    private _traverse(s: string): TrieNode | null {
        let node: TrieNode | null = this.root
        for (const ch of s) {
            const i = this._idx(ch)
            if (!node!.children[i]) return null
            node = node!.children[i]!
        }
        return node
    }
}

const trie = new Trie()
trie.insert("apple")
console.log(trie.search("apple"))   // true
console.log(trie.search("app"))     // false
console.log(trie.startsWith("app")) // true
trie.insert("app")
console.log(trie.search("app"))     // true
