// Pattern: Graphs — Topological Sort (Kahn's)
// Problem: Course Schedule II (LeetCode 210)
// Time: O(V + E), Space: O(V + E)

function findOrder(numCourses: number, prerequisites: number[][]): number[] {
    const inDegree = new Array(numCourses).fill(0)
    const graph: number[][] = Array.from({ length: numCourses }, () => [])
    for (const [course, prereq] of prerequisites) {
        graph[prereq].push(course)
        inDegree[course]++
    }
    const q: number[] = []
    for (let i = 0; i < numCourses; i++) {
        if (inDegree[i] === 0) q.push(i)
    }
    const order: number[] = []
    while (q.length) {
        const node = q.shift()!
        order.push(node)
        for (const neighbor of graph[node]) {
            inDegree[neighbor]--
            if (inDegree[neighbor] === 0) q.push(neighbor)
        }
    }
    return order.length === numCourses ? order : []
}

console.log(findOrder(2, [[1,0]])) // [0, 1]
console.log(findOrder(4, [[1,0],[2,0],[3,1],[3,2]])) // [0,1,2,3] or [0,2,1,3]
