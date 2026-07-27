// Pattern: Boyer-Moore Majority Vote
// Problem: Majority Element II (LeetCode 229)

function majorityElement(nums: number[]): number[] {
    let candidate1 = 0, candidate2 = 0
    let count1 = 0, count2 = 0

    for (const num of nums) {
        if (num === candidate1) count1++
        else if (num === candidate2) count2++
        else if (count1 === 0) { candidate1 = num; count1 = 1 }
        else if (count2 === 0) { candidate2 = num; count2 = 1 }
        else { count1--; count2-- }
    }

    count1 = 0; count2 = 0
    for (const num of nums) {
        if (num === candidate1) count1++
        else if (num === candidate2) count2++
    }

    const result: number[] = []
    const threshold = Math.floor(nums.length / 3)
    if (count1 > threshold) result.push(candidate1)
    if (count2 > threshold) result.push(candidate2)
    return result
}

// Time: O(n), Space: O(1)

console.log(majorityElement([3, 2, 3]))          // [3]
console.log(majorityElement([1, 1, 1, 3, 3, 2, 2, 2])) // [1, 2]
