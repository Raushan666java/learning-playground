// Pattern: Hash Set
// Problem: Contains Duplicate (LeetCode 217)

function containsDuplicate(nums: number[]): boolean {
    const seen = new Set<number>()
    for (const num of nums) {
        if (seen.has(num)) return true
        seen.add(num)
    }
    return false
}

// Time: O(n), Space: O(n)

console.log(containsDuplicate([1, 2, 3, 1])) // true
console.log(containsDuplicate([1, 2, 3, 4])) // false
