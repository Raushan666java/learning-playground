// Pattern: Prefix Sum + Hash Map
// Problem: Subarray Sum Equals K (LeetCode 560)

function subarraySum(nums: number[], k: number): number {
    const prefixCount = new Map<number, number>()
    prefixCount.set(0, 1)
    let sum = 0
    let count = 0

    for (const num of nums) {
        sum += num
        const diff = sum - k
        if (prefixCount.has(diff)) count += prefixCount.get(diff)!
        prefixCount.set(sum, (prefixCount.get(sum) ?? 0) + 1)
    }

    return count
}

// Time: O(n), Space: O(n)

console.log(subarraySum([1, 1, 1], 2))   // 2
console.log(subarraySum([1, 2, 3], 3))   // 2
