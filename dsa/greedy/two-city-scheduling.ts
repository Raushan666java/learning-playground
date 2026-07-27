// Pattern: Greedy — Two City Scheduling
// Problem: Two City Scheduling (LeetCode 1029)
// Time: O(n log n), Space: O(n)

function twoCitySchedCost(costs: number[][]): number {
    costs.sort((a, b) => (a[0] - a[1]) - (b[0] - b[1]))
    let total = 0
    const n = costs.length / 2
    for (let i = 0; i < n; i++) total += costs[i][0]
    for (let i = n; i < 2 * n; i++) total += costs[i][1]
    return total
}

console.log(twoCitySchedCost([[10,20],[30,200],[400,50],[30,20]])) // 110
