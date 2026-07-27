// Pattern: Trie with Top-3 Suggestions
// Problem: Design Search Autocomplete System (LeetCode 642)
// Time: O(n * L) build, O(L) input, Space: O(n * L)

class AutoNode {
    children: Map<string, AutoNode> = new Map()
    hot: number = 0
    isEnd: boolean = false
}

class AutocompleteSystem {
    private root: AutoNode = new AutoNode()
    private prefix: string = ''

    constructor(sentences: string[], times: number[]) {
        for (let i = 0; i < sentences.length; i++) {
            this._add(sentences[i], times[i])
        }
    }

    private _add(s: string, hot: number): void {
        let node = this.root
        for (const ch of s) {
            if (!node.children.has(ch)) node.children.set(ch, new AutoNode())
            node = node.children.get(ch)!
        }
        node.isEnd = true
        node.hot += hot
    }

    input(c: string): string[] {
        if (c === '#') {
            this._add(this.prefix, 1)
            this.prefix = ''
            return []
        }
        this.prefix += c
        let node: AutoNode | null = this.root
        for (const ch of this.prefix) {
            if (!node) break
            node = node.children.get(ch) || null
        }
        if (!node) return []

        const candidates: [string, number][] = []
        this._dfs(node, this.prefix, candidates)
        candidates.sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0]))
        return candidates.slice(0, 3).map(e => e[0])
    }

    private _dfs(node: AutoNode, path: string, acc: [string, number][]): void {
        if (node.isEnd) acc.push([path, node.hot])
        for (const [ch, child] of node.children) {
            this._dfs(child, path + ch, acc)
        }
    }
}

const acs = new AutocompleteSystem(["i love you","island","iroman","i love leetcode"], [5,3,2,2])
console.log(acs.input("i"))      // ["i love you", "island", "i love leetcode"]
console.log(acs.input(" "))      // ["i love you", "i love leetcode"]
console.log(acs.input("a"))      // []
console.log(acs.input("#"))      // []
