// Pattern: Prefix & Suffix Products
// Problem: Product of Array Except Self (LeetCode 238)

function productExceptSelf(nums: number[]): number[] {
    const n = nums.length
    const result: number[] = new Array(n).fill(1)

    let prefix = 1
    for (let i = 0; i < n; i++) {
        result[i] = prefix
        prefix *= nums[i]
    }

    let suffix = 1
    for (let i = n - 1; i >= 0; i--) {
        result[i] *= suffix
        suffix *= nums[i]
    }

    return result
}

// Time: O(n), Space: O(1) (output array excluded)

console.log(productExceptSelf([1, 2, 3, 4])) // [24, 12, 8, 6]
console.log(productExceptSelf([-1, 1, 0, -3, 3])) // [0, 0, 9, 0, 0]
