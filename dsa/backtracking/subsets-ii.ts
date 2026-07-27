// Pattern: Backtracking — Subsets II (with duplicates)
// Problem: Subsets II (LeetCode 90)
// Time: O(n * 2^n), Space: O(n * 2^n)

function subsetsWithDup(nums: number[]): number[][] {
    nums.sort((a, b) => a - b)
    const result: number[][] = []
    function backtrack(start: number, path: number[]): void {
        result.push([...path])
        for (let i = start; i < nums.length; i++) {
            if (i > start && nums[i] === nums[i - 1]) continue
            path.push(nums[i])
            backtrack(i + 1, path)
            path.pop()
        }
    }
    backtrack(0, [])
    return result
}

console.log(subsetsWithDup([1,2,2]))
// [[],[1],[1,2],[1,2,2],[2],[2,2]]
