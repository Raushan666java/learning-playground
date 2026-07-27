// Pattern: Backtracking — Combinations
// Problem: Combinations (LeetCode 77)
// Time: O(C(n,k) * k), Space: O(C(n,k) * k)

function combine(n: number, k: number): number[][] {
    const result: number[][] = []
    function backtrack(start: number, path: number[]): void {
        if (path.length === k) {
            result.push([...path])
            return
        }
        for (let i = start; i <= n; i++) {
            path.push(i)
            backtrack(i + 1, path)
            path.pop()
        }
    }
    backtrack(1, [])
    return result
}

console.log(combine(4, 2)) // [[1,2],[1,3],[1,4],[2,3],[2,4],[3,4]]
