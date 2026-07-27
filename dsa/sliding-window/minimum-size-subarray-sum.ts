// Pattern: Variable Sliding Window (Expand/Shrink)
// Problem: Minimum Size Subarray Sum (LeetCode 209)

function minSubArrayLen(target: number, nums: number[]): number {
    let left = 0, sum = 0, minLen = Infinity

    for (let right = 0; right < nums.length; right++) {
        sum += nums[right]

        while (sum >= target) {
            minLen = Math.min(minLen, right - left + 1)
            sum -= nums[left]
            left++
        }
    }

    return minLen === Infinity ? 0 : minLen
}

// Time: O(n), Space: O(1)

console.log(minSubArrayLen(7, [2, 3, 1, 2, 4, 3])) // 2
console.log(minSubArrayLen(4, [1, 4, 4]))            // 1
console.log(minSubArrayLen(11, [1, 1, 1, 1, 1, 1, 1, 1])) // 0
