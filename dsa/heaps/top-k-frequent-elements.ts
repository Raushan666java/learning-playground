// Pattern: Frequency Map + Min-Heap / Bucket Sort
// Problem: Top K Frequent Elements (LeetCode 347)

function topKFrequent(nums: number[], k: number): number[] {
    const freq = new Map<number, number>()
    for (const n of nums) freq.set(n, (freq.get(n) ?? 0) + 1)
    const bucket: number[][] = Array(nums.length + 1).fill(null).map(() => [])
    for (const [num, count] of freq) {
        bucket[count].push(num)
    }
    const result: number[] = []
    for (let i = bucket.length - 1; i >= 0 && result.length < k; i--) {
        for (const num of bucket[i]) {
            result.push(num)
            if (result.length === k) break
        }
    }
    return result
}

// Time: O(n), Space: O(n)

console.log(topKFrequent([1, 1, 1, 2, 2, 3], 2)) // [1, 2]
console.log(topKFrequent([1], 1))                // [1]
