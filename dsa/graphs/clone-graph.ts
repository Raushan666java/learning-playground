// Pattern: Graphs — DFS with hash map (deep copy)
// Problem: Clone Graph (LeetCode 133)
// Time: O(V + E), Space: O(V)

class _Node {
    val: number
    neighbors: _Node[]
    constructor(val?: number, neighbors?: _Node[]) {
        this.val = val ?? 0
        this.neighbors = neighbors ?? []
    }
}

function cloneGraph(node: _Node | null): _Node | null {
    const map = new Map<_Node, _Node>()
    return dfsClone(node, map)
}

function dfsClone(node: _Node | null, map: Map<_Node, _Node>): _Node | null {
    if (!node) return null
    if (map.has(node)) return map.get(node)!
    const copy = new _Node(node.val)
    map.set(node, copy)
    for (const n of node.neighbors) {
        copy.neighbors.push(dfsClone(n, map)!)
    }
    return copy
}

const n1 = new _Node(1), n2 = new _Node(2), n3 = new _Node(3), n4 = new _Node(4)
n1.neighbors = [n2, n4]; n2.neighbors = [n1, n3]
n3.neighbors = [n2, n4]; n4.neighbors = [n1, n3]
console.log(cloneGraph(n1)?.val) // 1
