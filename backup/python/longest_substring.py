# Longest Substring Without Repeating Characters (Sliding Window)

def longest_substring(s: str) -> int:
    """Return length of longest substring without repeating characters."""
    chars = set()
    left = 0
    max_len = 0

    for right in range(len(s)):
        while s[right] in chars:
            chars.remove(s[left])
            left += 1
        chars.add(s[right])
        max_len = max(max_len, right - left + 1)

    return max_len

# Example usage:
# print(longest_substring("abcabcbb"))  # Output: 3


# Complexity: O(n) time, O(min(n, m)) space where n=|s|, m=charset size