// Pattern: DP 1D — Best Time to Buy and Sell Stock
// Problem: Best Time to Buy and Sell Stock (LeetCode 121)
// Time: O(n), Space: O(1)

function maxProfit(prices: number[]): number {
    let min = prices[0], profit = 0
    for (let i = 1; i < prices.length; i++) {
        if (prices[i] < min) min = prices[i]
        else profit = Math.max(profit, prices[i] - min)
    }
    return profit
}

console.log(maxProfit([7,1,5,3,6,4])) // 5
