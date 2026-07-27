// Pattern: Sort String as Key
// Problem: Group Anagrams (LeetCode 49)

function groupAnagrams(strs: string[]): string[][] {
    const map = new Map<string, string[]>()

    for (const s of strs) {
        const key = s.split('').sort().join('')
        if (!map.has(key)) map.set(key, [])
        map.get(key)!.push(s)
    }

    return Array.from(map.values())
}

// Time: O(n * k log k), Space: O(n * k) where k = max string length

console.log(groupAnagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))
// [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]

console.log(groupAnagrams([""]))   // [[""]]
console.log(groupAnagrams(["a"]))  // [["a"]]
