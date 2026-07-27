// Pattern: Prefix Sum Mod K
// Problem: Subarray Sums Divisible by K (LeetCode 974)

function subarraysDivByK(nums: number[], k: number): number {
    const modCount = new Map<number, number>()
    modCount.set(0, 1)
    let sum = 0
    let count = 0

    for (const num of nums) {
        sum += num
        let mod = sum % k
        if (mod < 0) mod += k
        if (modCount.has(mod)) count += modCount.get(mod)!
        modCount.set(mod, (modCount.get(mod) ?? 0) + 1)
    }

    return count
}

// Time: O(n), Space: O(k)

console.log(subarraysDivByK([4, 5, 0, -2, -3, 1], 5)) // 7
console.log(subarraysDivByK([5], 9))                   // 0
