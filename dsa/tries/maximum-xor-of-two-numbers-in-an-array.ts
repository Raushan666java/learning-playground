// Pattern: Binary Trie (Bit by Bit)
// Problem: Maximum XOR of Two Numbers in an Array (LeetCode 421)
// Time: O(n * 32), Space: O(n * 32)

class BitTrieNode {
    children: (BitTrieNode | null)[] = [null, null]
}

function findMaximumXOR(nums: number[]): number {
    const root = new BitTrieNode()
    for (const num of nums) {
        let node = root
        for (let b = 31; b >= 0; b--) {
            const bit = (num >>> b) & 1
            if (!node.children[bit]) node.children[bit] = new BitTrieNode()
            node = node.children[bit]!
        }
    }

    let maxXor = 0
    for (const num of nums) {
        let node = root
        let xor = 0
        for (let b = 31; b >= 0; b--) {
            const bit = (num >>> b) & 1
            const opposite = bit ^ 1
            if (node.children[opposite]) {
                xor |= (1 << b)
                node = node.children[opposite]!
            } else {
                node = node.children[bit]!
            }
        }
        maxXor = Math.max(maxXor, xor)
    }
    return maxXor
}

console.log(findMaximumXOR([3, 10, 5, 25, 2, 8])) // 28 (5 ^ 25)
console.log(findMaximumXOR([14, 70, 53, 83, 49, 91, 36, 80, 92, 51, 66, 70])) // 127
