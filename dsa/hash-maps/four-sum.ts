// Pattern: Hash Map for Pair Sums
// Problem: 4Sum (LeetCode 18) — Hash Map Approach

function fourSumHashMap(nums: number[], target: number): number[][] {
    const result: number[][] = []
    const n = nums.length
    if (n < 4) return result

    nums.sort((a, b) => a - b)
    const pairSumMap = new Map<number, [number, number][]>()

    for (let i = 0; i < n - 1; i++) {
        for (let j = i + 1; j < n; j++) {
            const sum = nums[i] + nums[j]
            if (!pairSumMap.has(sum)) pairSumMap.set(sum, [])
            pairSumMap.get(sum)!.push([i, j])
        }
    }

    const seen = new Set<string>()

    for (let i = 0; i < n - 1; i++) {
        for (let j = i + 1; j < n; j++) {
            const need = target - (nums[i] + nums[j])
            const pairs = pairSumMap.get(need)
            if (!pairs) continue

            for (const [p, q] of pairs) {
                if (p <= j) continue
                const quad = [nums[i], nums[j], nums[p], nums[q]]
                const key = quad.join(",")
                if (!seen.has(key)) {
                    seen.add(key)
                    result.push(quad)
                }
            }
        }
    }

    return result
}

// Time: O(n² log n) average, Space: O(n²)

console.log(fourSumHashMap([1, 0, -1, 0, -2, 2], 0))
// [[-2, -1, 1, 2], [-2, 0, 0, 2], [-1, 0, 0, 1]]

console.log(fourSumHashMap([2, 2, 2, 2, 2], 8))
// [[2, 2, 2, 2]]
