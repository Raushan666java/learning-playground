// Pattern: Graphs — Union-Find (cycle detection)
// Problem: Redundant Connection (LeetCode 684)
// Time: O(N * α(N)), Space: O(N)

function findRedundantConnection(edges: number[][]): number[] {
    const parent: number[] = []
    for (let i = 0; i <= edges.length; i++) parent[i] = i

    function find(x: number): number {
        if (parent[x] !== x) parent[x] = find(parent[x])
        return parent[x]
    }

    function union(x: number, y: number): boolean {
        const rx = find(x), ry = find(y)
        if (rx === ry) return false
        parent[ry] = rx
        return true
    }

    for (const [u, v] of edges) {
        if (!union(u, v)) return [u, v]
    }
    return []
}

console.log(findRedundantConnection([[1,2],[1,3],[2,3]])) // [2, 3]
