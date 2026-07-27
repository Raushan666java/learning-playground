// Pattern: Greedy — Maximum Units on a Truck
// Problem: Maximum Units on a Truck (LeetCode 1710)
// Time: O(n log n), Space: O(1)

function maximumUnits(boxTypes: number[][], truckSize: number): number {
    boxTypes.sort((a, b) => b[1] - a[1])
    let total = 0
    for (const [count, units] of boxTypes) {
        const take = Math.min(count, truckSize)
        total += take * units
        truckSize -= take
        if (truckSize === 0) break
    }
    return total
}

console.log(maximumUnits([[1,3],[2,2],[3,1]], 4)) // 8
