def longest_unique_substring(s):
    """Longest substring with all distinct chars. O(n) time, O(k) space."""
    seen = {}          # char -> last index where it appeared
    left = 0           # start of current window
    best = 0

    for right, ch in enumerate(s):
        if ch in seen and seen[ch] >= left:
            left = seen[ch] + 1   # slide window past the duplicate
        seen[ch] = right
        best = max(best, right - left + 1)

    return best


def longest_unique_substring_bruteforce(s):
    """O(n^2) baseline to check the O(n) version against."""
    best = 0
    for i in range(len(s)):
        seen = set()
        for j in range(i, len(s)):
            if s[j] in seen:
                break
            seen.add(s[j])
            best = max(best, j - i + 1)
    return best


def longest_unique_substring_set(s):
    """Same O(n) idea but with a set: jump left forward one char at a time."""
    window = set()
    left = 0
    best = 0

    for right, ch in enumerate(s):
        while ch in window:
            window.remove(s[left])
            left += 1
        window.add(ch)
        best = max(best, len(window))

    return best


if __name__ == "__main__":
    cases = [
        "abcabcbb",
        "bbbbb",
        "pwwkew",
        "",
        "au",
        "dvdf",
        "abba",
        "tmmzuxt",
    ]

    for s in cases:
        fast = longest_unique_substring(s)
        set_v = longest_unique_substring_set(s)
        slow = longest_unique_substring_bruteforce(s)
        print(
            f"{s!r:14} dict={fast} set={set_v} brute={slow} "
            f"{'OK' if fast == set_v == slow else 'MISMATCH'}"
        )

    # abcbad -> longest unique is "abc" or "bad" = 3
    # sliding window keeps the LONGEST window whose chars never repeat