// Pattern: Greedy Bit Prefix (No Trie Version)
// Problem: Maximum XOR of Two Numbers in an Array (LeetCode 421)
// Time: O(n * 32), Space: O(1)

function findMaximumXOR(nums: number[]): number {
    let max = 0, mask = 0
    for (let b = 31; b >= 0; b--) {
        mask |= (1 << b)
        const prefixes = new Set<number>()
        for (const num of nums) prefixes.add(num & mask)
        const candidate = max | (1 << b)
        for (const p of prefixes) {
            if (prefixes.has(p ^ candidate)) {
                max = candidate
                break
            }
        }
    }
    return max
}

console.log(findMaximumXOR([3, 10, 5, 25, 2, 8])) // 28
console.log(findMaximumXOR([14, 70, 53, 83, 49, 91, 36, 80, 92, 51, 66, 70])) // 127
