// Pattern: Backtracking — Permutations II (with duplicates)
// Problem: Permutations II (LeetCode 47)
// Time: O(n * n!), Space: O(n * n!)

function permuteUnique(nums: number[]): number[][] {
    nums.sort((a, b) => a - b)
    const result: number[][] = []
    const used = new Array(nums.length).fill(false)
    function backtrack(path: number[]): void {
        if (path.length === nums.length) {
            result.push([...path])
            return
        }
        for (let i = 0; i < nums.length; i++) {
            if (used[i]) continue
            if (i > 0 && nums[i] === nums[i - 1] && !used[i - 1]) continue
            used[i] = true
            path.push(nums[i])
            backtrack(path)
            path.pop()
            used[i] = false
        }
    }
    backtrack([])
    return result
}

console.log(permuteUnique([1,1,2]))
