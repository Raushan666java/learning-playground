// Pattern: Trie + DFS for Suggestions
// Problem: Search Suggestions System (LeetCode 1268)
// Time: O(n * L) build, O(L + m) search, Space: O(n * L)

class TrieNode {
    children: (TrieNode | null)[] = new Array(26).fill(null)
    suggestions: string[] = []
}

function suggestedProducts(products: string[], searchWord: string): string[][] {
    const root = new TrieNode()
    products.sort()
    for (const p of products) {
        let node = root
        for (const ch of p) {
            const i = ch.charCodeAt(0) - 97
            if (!node.children[i]) node.children[i] = new TrieNode()
            node = node.children[i]!
            if (node.suggestions.length < 3) node.suggestions.push(p)
        }
    }

    const result: string[][] = []
    let node: TrieNode | null = root
    for (const ch of searchWord) {
        const i = ch.charCodeAt(0) - 97
        node = node ? node.children[i] : null
        result.push(node ? node.suggestions : [])
    }
    return result
}

console.log(suggestedProducts(["mobile","mouse","moneypot","monitor","mousepad"], "mouse"))
// [["mobile","moneypot","monitor"],["mobile","moneypot","monitor"],["mouse","mousepad"],["mouse","mousepad"],["mouse","mousepad"]]
