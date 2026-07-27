// Pattern: Graphs — Dijkstra (shortest path)
// Problem: Network Delay Time (LeetCode 743)
// Time: O(E log V) with heap, Space: O(V + E)

function networkDelayTime(times: number[][], n: number, k: number): number {
    const graph: [number, number][][] = Array.from({ length: n + 1 }, () => [])
    for (const [u, v, w] of times) graph[u].push([v, w])

    const dist = new Array(n + 1).fill(Infinity)
    dist[k] = 0
    const pq: [number, number][] = [[0, k]]

    while (pq.length) {
        pq.sort((a, b) => a[0] - b[0])
        const [d, u] = pq.shift()!
        if (d > dist[u]) continue
        for (const [v, w] of graph[u]) {
            const nd = d + w
            if (nd < dist[v]) {
                dist[v] = nd
                pq.push([nd, v])
            }
        }
    }

    let max = 0
    for (let i = 1; i <= n; i++) {
        if (dist[i] === Infinity) return -1
        max = Math.max(max, dist[i])
    }
    return max
}

console.log(networkDelayTime([[2,1,1],[2,3,1],[3,4,1]], 4, 2)) // 2
