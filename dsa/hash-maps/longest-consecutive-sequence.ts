// Pattern: Set, Only Extend from Sequence Start
// Problem: Longest Consecutive Sequence (LeetCode 128)

function longestConsecutive(nums: number[]): number {
    const set = new Set(nums)
    let longest = 0

    for (const num of set) {
        if (!set.has(num - 1)) {
            let curr = num
            let len = 1
            while (set.has(curr + 1)) {
                curr++
                len++
            }
            longest = Math.max(longest, len)
        }
    }

    return longest
}

// Time: O(n), Space: O(n)

console.log(longestConsecutive([100, 4, 200, 1, 3, 2])) // 4
console.log(longestConsecutive([0, 3, 7, 2, 5, 8, 4, 6, 0, 1])) // 9
