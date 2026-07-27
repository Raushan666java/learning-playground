// Pattern: Greedy — Gas Station (circular tour)
// Problem: Gas Station (LeetCode 134)
// Time: O(n), Space: O(1)

function canCompleteCircuit(gas: number[], cost: number[]): number {
    let total = 0, curr = 0, start = 0
    for (let i = 0; i < gas.length; i++) {
        const diff = gas[i] - cost[i]
        total += diff
        curr += diff
        if (curr < 0) {
            start = i + 1
            curr = 0
        }
    }
    return total >= 0 ? start : -1
}

console.log(canCompleteCircuit([1,2,3,4,5], [3,4,5,1,2])) // 3
