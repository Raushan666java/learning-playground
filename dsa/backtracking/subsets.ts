// Pattern: Backtracking — Subsets
// Problem: Subsets (LeetCode 78)
// Time: O(n * 2^n), Space: O(n * 2^n)

function subsets(nums: number[]): number[][] {
    const result: number[][] = []
    function backtrack(start: number, path: number[]): void {
        result.push([...path])
        for (let i = start; i < nums.length; i++) {
            path.push(nums[i])
            backtrack(i + 1, path)
            path.pop()
        }
    }
    backtrack(0, [])
    return result
}

console.log(subsets([1,2,3]))
// [[],[1],[2],[1,2],[3],[1,3],[2,3],[1,2,3]]
