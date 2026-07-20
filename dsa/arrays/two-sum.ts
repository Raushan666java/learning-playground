// Pattern: Hash Map
// Problem: Two Sum (LeetCode 1)

function twoSumBrute(nums: number[], target: number): number[] {
    for (let i = 0; i < nums.length; i++) {
        for (let j = i + 1; j < nums.length; j++) {
            if (nums[i] + nums[j] === target) return [i, j]
        }
    }
    return []
}

function twoSum(nums: number[], target: number): number[] {
    const map = new Map<number, number>()
    for (let i = 0; i < nums.length; i++) {
        const diff = target - nums[i]
        if (map.has(diff)) return [map.get(diff)!, i]
        map.set(nums[i], i)
    }
    return []
}

console.log(twoSumBrute([2, 7, 11, 15], 9)) // [0, 1]
console.log(twoSum([2, 7, 11, 15], 9))      // [0, 1]
