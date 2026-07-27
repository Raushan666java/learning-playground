// Pattern: Trie with Cumulative Sum
// Problem: Map Sum Pairs (LeetCode 677)
// Time: O(L) insert, O(L) sum, Space: O(Σ keys * L)

class SumNode {
    children: (SumNode | null)[] = new Array(26).fill(null)
    value: number = 0
    sum: number = 0
}

class MapSum {
    private root: SumNode = new SumNode()
    private map: Map<string, number> = new Map()

    private _idx(ch: string): number { return ch.charCodeAt(0) - 97 }

    insert(key: string, val: number): void {
        const delta = val - (this.map.get(key) || 0)
        this.map.set(key, val)
        let node = this.root
        for (const ch of key) {
            const i = this._idx(ch)
            if (!node.children[i]) node.children[i] = new SumNode()
            node = node.children[i]!
            node.sum += delta
        }
        node.value = val
    }

    sum(prefix: string): number {
        let node: SumNode | null = this.root
        for (const ch of prefix) {
            const i = this._idx(ch)
            if (!node) return 0
            node = node.children[i]
        }
        return node ? node.sum : 0
    }
}

const ms = new MapSum()
ms.insert("apple", 3)
console.log(ms.sum("ap")) // 3
ms.insert("app", 2)
console.log(ms.sum("ap")) // 5
ms.insert("apple", 1)
console.log(ms.sum("ap")) // 3
