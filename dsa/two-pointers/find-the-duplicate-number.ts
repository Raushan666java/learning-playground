// Pattern: Floyd's Cycle Detection (Index/Value)
// Problem: Find the Duplicate Number (LeetCode 287)

function findDuplicate(nums: number[]): number {
    let slow = nums[0]
    let fast = nums[0]

    do {
        slow = nums[slow]
        fast = nums[nums[fast]]
    } while (slow !== fast)

    slow = nums[0]
    while (slow !== fast) {
        slow = nums[slow]
        fast = nums[fast]
    }

    return slow
}

// Time: O(n), Space: O(1)

console.log(findDuplicate([1, 3, 4, 2, 2])) // 2
console.log(findDuplicate([3, 1, 3, 4, 2])) // 3
