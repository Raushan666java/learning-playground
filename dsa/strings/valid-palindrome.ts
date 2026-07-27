// Pattern: Two Pointers
// Problem: Valid Palindrome (LeetCode 125)

function isPalindrome(s: string): boolean {
    let left = 0
    let right = s.length - 1

    while (left < right) {
        while (left < right && !isAlphanumeric(s[left])) left++
        while (left < right && !isAlphanumeric(s[right])) right--
        if (s[left].toLowerCase() !== s[right].toLowerCase()) return false
        left++
        right--
    }

    return true
}

function isAlphanumeric(ch: string): boolean {
    const code = ch.charCodeAt(0)
    return (
        (code >= 48 && code <= 57) ||
        (code >= 65 && code <= 90) ||
        (code >= 97 && code <= 122)
    )
}

// Time: O(n), Space: O(1)

console.log(isPalindrome("A man, a plan, a canal: Panama")) // true
console.log(isPalindrome("race a car"))                     // false
console.log(isPalindrome(" "))                              // true
