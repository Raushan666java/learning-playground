// Pattern: Two Pointers (In-Place Swap)
// Problem: Reverse String (LeetCode 344)

function reverseString(s: string[]): void {
    let left = 0
    let right = s.length - 1
    while (left < right) {
        const tmp = s[left]
        s[left] = s[right]
        s[right] = tmp
        left++
        right--
    }
}

// Time: O(n), Space: O(1)

const s1 = ['h', 'e', 'l', 'l', 'o']
reverseString(s1)
console.log(s1) // ['o', 'l', 'l', 'e', 'h']

const s2 = ['H', 'a', 'n', 'n', 'a', 'h']
reverseString(s2)
console.log(s2) // ['h', 'a', 'n', 'n', 'a', 'H']
