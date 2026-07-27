// Pattern: Graphs — Topological Sort (Kahn's)
// Problem: Course Schedule (LeetCode 207)
// Time: O(V + E), Space: O(V + E)

function canFinish(numCourses: number, prerequisites: number[][]): boolean {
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
    let taken = 0
    while (q.length) {
        const node = q.shift()!
        taken++
        for (const neighbor of graph[node]) {
            inDegree[neighbor]--
            if (inDegree[neighbor] === 0) q.push(neighbor)
        }
    }
    return taken === numCourses
}

console.log(canFinish(2, [[1,0]])) // true
console.log(canFinish(2, [[1,0],[0,1]])) // false
