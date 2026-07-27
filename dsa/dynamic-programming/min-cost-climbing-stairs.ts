// Pattern: DP 1D — Min Cost
// Problem: Min Cost Climbing Stairs (LeetCode 746)
// Time: O(n), Space: O(1)

function minCostClimbingStairs(cost: number[]): number {
    let a = cost[0], b = cost[1]
    for (let i = 2; i < cost.length; i++) {
        const c = cost[i] + Math.min(a, b)
        a = b
        b = c
    }
    return Math.min(a, b)
}

console.log(minCostClimbingStairs([10,15,20])) // 15
