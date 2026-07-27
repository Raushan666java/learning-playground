// Pattern: Left + Right, Adjust Based on Sum
// Problem: Two Sum II — Input Array Is Sorted (LeetCode 167)

function twoSumSorted(numbers: number[], target: number): number[] {
    let left = 0
    let right = numbers.length - 1

    while (left < right) {
        const sum = numbers[left] + numbers[right]
        if (sum === target) return [left + 1, right + 1]
        if (sum < target) left++
        else right--
    }

    return []
}

// Time: O(n), Space: O(1)

console.log(twoSumSorted([2, 7, 11, 15], 9)) // [1, 2]
console.log(twoSumSorted([2, 3, 4], 6))      // [1, 3]
console.log(twoSumSorted([-1, 0], -1))       // [1, 2]
