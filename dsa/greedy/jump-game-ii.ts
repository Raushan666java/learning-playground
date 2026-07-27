// Pattern: Greedy — Jump Game II (min jumps)
// Problem: Jump Game II (LeetCode 45)
// Time: O(n), Space: O(1)

function jump(nums: number[]): number {
    let jumps = 0, curEnd = 0, far = 0
    for (let i = 0; i < nums.length - 1; i++) {
        far = Math.max(far, i + nums[i])
        if (i === curEnd) {
            jumps++
            curEnd = far
        }
    }
    return jumps
}

console.log(jump([2,3,1,1,4])) // 2
