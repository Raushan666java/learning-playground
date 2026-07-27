// Pattern: Slow Pointer Overwrites Matches
// Problem: Remove Element (LeetCode 27)

function removeElement(nums: number[], val: number): number {
    let slow = 0

    for (let fast = 0; fast < nums.length; fast++) {
        if (nums[fast] !== val) {
            nums[slow] = nums[fast]
            slow++
        }
    }

    return slow
}

// Time: O(n), Space: O(1)

console.log(removeElement([3, 2, 2, 3], 3))       // 2
console.log(removeElement([0, 1, 2, 2, 3, 0, 4, 2], 2)) // 5
