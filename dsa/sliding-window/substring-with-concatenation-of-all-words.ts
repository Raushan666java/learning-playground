// Pattern: Sliding Window over Word-Length Chunks
// Problem: Substring with Concatenation of All Words (LeetCode 30)

function findSubstring(s: string, words: string[]): number[] {
    if (words.length === 0 || s.length === 0) return []

    const wordLen = words[0].length
    const totalLen = wordLen * words.length
    const wordCount = new Map<string, number>()
    for (const w of words) wordCount.set(w, (wordCount.get(w) ?? 0) + 1)

    const result: number[] = []

    for (let offset = 0; offset < wordLen; offset++) {
        let left = offset
        let matched = 0
        const seen = new Map<string, number>()

        for (let right = offset; right + wordLen <= s.length; right += wordLen) {
            const word = s.slice(right, right + wordLen)

            if (wordCount.has(word)) {
                seen.set(word, (seen.get(word) ?? 0) + 1)
                matched++

                while (seen.get(word)! > wordCount.get(word)!) {
                    const leftWord = s.slice(left, left + wordLen)
                    seen.set(leftWord, seen.get(leftWord)! - 1)
                    matched--
                    left += wordLen
                }

                if (matched === words.length) result.push(left)
            } else {
                seen.clear()
                matched = 0
                left = right + wordLen
            }
        }
    }

    return result
}

// Time: O(n * wordLen), Space: O(m) where m = words length

console.log(findSubstring("barfoothefoobarman", ["foo", "bar"])) // [0, 9]
console.log(findSubstring("wordgoodgoodgoodbestword", ["word", "good", "best", "word"])) // []
