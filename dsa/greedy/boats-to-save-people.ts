// Pattern: Greedy — Boats to Save People
// Problem: Boats to Save People (LeetCode 881)
// Time: O(n log n), Space: O(1)

function numRescueBoats(people: number[], limit: number): number {
    people.sort((a, b) => a - b)
    let l = 0, r = people.length - 1, boats = 0
    while (l <= r) {
        if (people[l] + people[r] <= limit) l++
        r--
        boats++
    }
    return boats
}

console.log(numRescueBoats([1,2], 3)) // 1
console.log(numRescueBoats([3,2,2,1], 3)) // 3
