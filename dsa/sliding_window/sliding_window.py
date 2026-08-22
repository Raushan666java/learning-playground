# Sliding Window - 10 Essential Problems (Python)

# 1. Maximum Average Subarray (LeetCode 643)
def find_max_average(nums, k):
    window_sum = sum(nums[:k])
    max_sum = window_sum
    for i in range(k, len(nums)):
        window_sum += nums[i] - nums[i - k]
        max_sum = max(max_sum, window_sum)
    return max_sum / k

# 2. Longest Substring Without Repeating (LeetCode 3)
def length_of_longest_substring(s):
    seen = {}
    left = max_len = 0
    for right, char in enumerate(s):
        if char in seen and seen[char] >= left:
            left = seen[char] + 1
        seen[char] = right
        max_len = max(max_len, right - left + 1)
    return max_len

# 3. Minimum Window Substring (LeetCode 76)
from collections import Counter
def min_window(s, t):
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

# 4. Subarray Product Less Than K (LeetCode 713)
def num_subarray_product_less_than_k(nums, k):
    if k <= 1:
        return 0
    count = 0
    product = 1
    left = 0
    for right, num in enumerate(nums):
        product *= num
        while product >= k:
            product /= nums[left]
            left += 1
        count += right - left + 1
    return count

# 5. Longest Repeating Character Replacement (LeetCode 424)
def character_replacement(s, k):
    count = {}
    max_count = max_length = left = 0
    for right, char in enumerate(s):
        count[char] = count.get(char, 0) + 1
        max_count = max(max_count, count[char])
        while (right - left + 1) - max_count > k:
            count[s[left]] -= 1
            left += 1
        max_length = max(max_length, right - left + 1)
    return max_length

# 6. Permutation in String (LeetCode 567)
def check_inclusion(s1, s2):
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

# 7. Minimum Size Subarray Sum (LeetCode 209)
def min_sub_array_len(target, nums):
    left = 0
    total = 0
    min_len = float('inf')
    for right, num in enumerate(nums):
        total += num
        while total >= target:
            min_len = min(min_len, right - left + 1)
            total -= nums[left]
            left += 1
    return min_len if min_len != float('inf') else 0

# 8. Find All Anagrams (LeetCode 438)
def find_anagrams(s, p):
    if len(s) < len(p):
        return []
    p_count = Counter(p)
    s_count = Counter()
    result = []
    
    for i in range(len(s)):
        s_count[s[i]] += 1
        if i >= len(p):
            s_count[s[i - len(p)]] -= 1
            if s_count[s[i - len(p)]] == 0:
                del s_count[s[i - len(p)]]
        if s_count == p_count:
            result.append(i - len(p) + 1)
    return result

# 9. Maximum Points from Cards (LeetCode 1423)
def max_score(card_points, k):
    n = len(card_points)
    total = sum(card_points[:k])
    max_points = total
    for i in range(k):
        total -= card_points[k - 1 - i]
        total += card_points[n - 1 - i]
        max_points = max(max_points, total)
    return max_points

# 10. Sliding Window Maximum (LeetCode 239)
from collections import deque
def max_sliding_window(nums, k):
    result = []
    dq = deque()
    
    for i, num in enumerate(nums):
        while dq and dq[0] < i - k + 1:
            dq.popleft()
        while dq and nums[dq[-1]] < num:
            dq.pop()
        dq.append(i)
        if i >= k - 1:
            result.append(nums[dq[0]])
    
    return result

# Test
if __name__ == "__main__":
    print("Max Average:", find_max_average([1,12,-5,-6,50,3], 4))
    print("Longest Substring:", length_of_longest_substring("abcabcbb"))
    print("Min Window:", min_window("ADOBECODEBANC", "ABC"))
    print("Subarray Product:", num_subarray_product_less_than_k([10,5,2,6], 100))
    print("Min Subarray:", min_sub_array_len(7, [2,3,1,2,4,3]))
    print("Find Anagrams:", find_anagrams("cbaebabacd", "abc"))
    print("Sliding Max:", max_sliding_window([1,3,-1,-3,5,3,6,7], 3))
