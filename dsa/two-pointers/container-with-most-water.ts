// Pattern: Two Ends, Move Shorter Wall
// Problem: Container With Most Water (LeetCode 11)

function maxArea(height: number[]): number {
    let left = 0, right = height.length - 1, maxWater = 0

    while (left < right) {
        const h = Math.min(height[left], height[right])
        const w = right - left
        maxWater = Math.max(maxWater, h * w)

        if (height[left] < height[right]) left++
        else right--
    }

    return maxWater
}

// Time: O(n), Space: O(1)

console.log(maxArea([1, 8, 6, 2, 5, 4, 8, 3, 7])) // 49
console.log(maxArea([1, 1]))                        // 1
