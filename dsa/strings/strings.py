# Strings - 12 Essential Problems (Python)

# 1. Valid Anagram (LeetCode 242)
def is_anagram(s, t):
    if len(s) != len(t):
        return False
    count = {}
    for c in s:
        count[c] = count.get(c, 0) + 1
    for c in t:
        count[c] = count.get(c, 0) - 1
        if count[c] < 0:
            return False
    return True

# 2. Valid Palindrome (LeetCode 125)
def is_palindrome(s):
    cleaned = ''.join(c.lower() for c in s if c.isalnum())
    return cleaned == cleaned[::-1]

# 3. Longest Substring Without Repeating (LeetCode 3)
def length_of_longest_substring(s):
    seen = {}
    left = max_len = 0
    for right, char in enumerate(s):
        if char in seen and seen[char] >= left:
            left = seen[char] + 1
        seen[char] = right
        max_len = max(max_len, right - left + 1)
    return max_len

# 4. Longest Palindromic Substring (LeetCode 5)
def longest_palindrome(s):
    def expand(l, r):
        while l >= 0 and r < len(s) and s[l] == s[r]:
            l -= 1
            r += 1
        return s[l + 1:r]
    
    result = ""
    for i in range(len(s)):
        odd = expand(i, i)
        even = expand(i, i + 1)
        result = max(result, odd, even, key=len)
    return result

# 5. Group Anagrams (LeetCode 49)
def group_anagrams(strs):
    groups = {}
    for s in strs:
        key = tuple(sorted(s))
        groups.setdefault(key, []).append(s)
    return list(groups.values())

# 6. Minimum Window Substring (LeetCode 76)
def min_window(s, t):
    from collections import Counter
    need = Counter(t)
    missing = len(t)
    left = start = end = 0
    
    for right, char in enumerate(s, 1):
        if need[char] > 0:
            missing -= 1
        need[char] -= 1
        
        if missing == 0:
            while left < right and need[s[left]] < 0:
                need[s[left]] += 1
                left += 1
            if end == 0 or right - left < end - start:
                start, end = left, right
            need[s[left]] += 1
            missing += 1
            left += 1
    
    return s[start:end]

# 7. Valid Parentheses (LeetCode 20)
def is_valid(s):
    stack = []
    mapping = {')': '(', '}': '{', ']': '['}
    for char in s:
        if char in mapping:
            if not stack or stack[-1] != mapping[char]:
                return False
            stack.pop()
        else:
            stack.append(char)
    return not stack

# 8. Reverse String (LeetCode 344)
def reverse_string(s):
    left, right = 0, len(s) - 1
    while left < right:
        s[left], s[right] = s[right], s[left]
        left += 1
        right -= 1

# 9. Longest Common Prefix (LeetCode 14)
def longest_common_prefix(strs):
    if not strs:
        return ""
    prefix = strs[0]
    for s in strs[1:]:
        while not s.startswith(prefix):
            prefix = prefix[:-1]
            if not prefix:
                return ""
    return prefix

# 10. Permutation in String (LeetCode 567)
def check_inclusion(s1, s2):
    from collections import Counter
    if len(s1) > len(s2):
        return False
    
    s1_count = Counter(s1)
    window_count = Counter()
    
    for i in range(len(s2)):
        window_count[s2[i]] += 1
        if i >= len(s1):
            window_count[s2[i - len(s1)]] -= 1
        if window_count == s1_count:
            return True
    return False

# 11. Palindromic Substrings (LeetCode 647)
def count_substrings(s):
    count = 0
    for i in range(len(s)):
        # Odd length
        l, r = i, i
        while l >= 0 and r < len(s) and s[l] == s[r]:
            count += 1
            l -= 1
            r += 1
        # Even length
        l, r = i, i + 1
        while l >= 0 and r < len(s) and s[l] == s[r]:
            count += 1
            l -= 1
            r += 1
    return count

# 12. Decode String (LeetCode 394)
def decode_string(s):
    stack = []
    current_num = 0
    current_str = ""
    
    for char in s:
        if char.isdigit():
            current_num = current_num * 10 + int(char)
        elif char == '[':
            stack.append((current_str, current_num))
            current_str = ""
            current_num = 0
        elif char == ']':
            prev_str, num = stack.pop()
            current_str = prev_str + current_str * num
        else:
            current_str += char
    
    return current_str

# Test all functions
if __name__ == "__main__":
    print("Is Anagram:", is_anagram("anagram", "nagaram"))
    print("Is Palindrome:", is_palindrome("A man, a plan, a canal: Panama"))
    print("Longest Substring:", length_of_longest_substring("abcabcbb"))
    print("Longest Palindrome:", longest_palindrome("babad"))
    print("Group Anagrams:", group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))
    print("Min Window:", min_window("ADOBECODEBANC", "ABC"))
    print("Valid Parentheses:", is_valid("()[]{}"))
    print("Count Substrings:", count_substrings("abc"))
    print("Decode String:", decode_string("3[a2[c]]"))
