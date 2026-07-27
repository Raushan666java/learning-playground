// Pattern: Greedy — Lemonade Change
// Problem: Lemonade Change (LeetCode 860)
// Time: O(n), Space: O(1)

function lemonadeChange(bills: number[]): boolean {
    let five = 0, ten = 0
    for (const b of bills) {
        if (b === 5) five++
        else if (b === 10) { five--; ten++ }
        else if (ten) { ten--; five-- }
        else five -= 3
        if (five < 0) return false
    }
    return true
}

console.log(lemonadeChange([5,5,5,10,20])) // true
