// Pattern: Backtracking — Combination Sum II (each used once)
// Problem: Combination Sum II (LeetCode 40)
// Time: O(2^n), Space: O(n)

function combinationSum2(candidates: number[], target: number): number[][] {
    candidates.sort((a, b) => a - b)
    const result: number[][] = []
    function backtrack(start: number, path: number[], sum: number): void {
        if (sum === target) {
            result.push([...path])
            return
        }
        for (let i = start; i < candidates.length; i++) {
            if (i > start && candidates[i] === candidates[i - 1]) continue
            if (sum + candidates[i] > target) break
            path.push(candidates[i])
            backtrack(i + 1, path, sum + candidates[i])
            path.pop()
        }
    }
    backtrack(0, [], 0)
    return result
}

console.log(combinationSum2([10,1,2,7,6,1,5], 8))
// [[1,1,6],[1,2,5],[1,7],[2,6]]
