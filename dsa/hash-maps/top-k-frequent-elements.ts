// Pattern: Frequency Map + Bucket Sort
// Problem: Top K Frequent Elements (LeetCode 347)

function topKFrequent(nums: number[], k: number): number[] {
    const freq = new Map<number, number>()
    for (const num of nums) freq.set(num, (freq.get(num) ?? 0) + 1)

    const buckets: number[][] = new Array(nums.length + 1)
    for (let i = 0; i < buckets.length; i++) buckets[i] = []

    for (const [num, count] of freq) buckets[count].push(num)

    const result: number[] = []
    for (let i = buckets.length - 1; i >= 0 && result.length < k; i--) {
        for (const num of buckets[i]) {
            result.push(num)
            if (result.length === k) break
        }
    }

    return result
}

// Time: O(n), Space: O(n)

console.log(topKFrequent([1, 1, 1, 2, 2, 3], 2)) // [1, 2]
console.log(topKFrequent([1], 1))                 // [1]
