// Pattern: DP 1D — House Robber on frequency-summed array
// Problem: Delete and Earn (LeetCode 740)
// Time: O(n + maxVal), Space: O(maxVal)

function deleteAndEarn(nums: number[]): number {
    const maxVal = Math.max(...nums)
    const points = new Array(maxVal + 1).fill(0)
    for (const n of nums) points[n] += n

    let prev = 0, curr = 0
    for (let i = 1; i <= maxVal; i++) {
        const tmp = curr
        curr = Math.max(curr, prev + points[i])
        prev = tmp
    }
    return curr
}

console.log(deleteAndEarn([3,4,2])) // 6
