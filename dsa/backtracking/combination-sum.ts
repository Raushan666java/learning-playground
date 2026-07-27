// Pattern: Backtracking — Combination Sum (unbounded)
// Problem: Combination Sum (LeetCode 39)
// Time: O(2^(target/min)), Space: O(target/min)

function combinationSum(candidates: number[], target: number): number[][] {
    const result: number[][] = []
    function backtrack(start: number, path: number[], sum: number): void {
        if (sum === target) {
            result.push([...path])
            return
        }
        for (let i = start; i < candidates.length; i++) {
            if (sum + candidates[i] > target) continue
            path.push(candidates[i])
            backtrack(i, path, sum + candidates[i])
            path.pop()
        }
    }
    backtrack(0, [], 0)
    return result
}

console.log(combinationSum([2,3,6,7], 7)) // [[2,2,3],[7]]
