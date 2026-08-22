# Bit Manipulation - 8 Essential Problems (Python)

# 1. Single Number (LeetCode 136)
def single_number(nums):
    result = 0
    for num in nums:
        result ^= num
    return result

# 2. Number of 1 Bits (LeetCode 191)
def hamming_weight(n):
    count = 0
    while n:
        count += 1
        n &= n - 1
    return count

# 3. Counting Bits (LeetCode 338)
def count_bits(n):
    result = [0] * (n + 1)
    for i in range(1, n + 1):
        result[i] = result[i >> 1] + (i & 1)
    return result

# 4. Missing Number (LeetCode 268)
def missing_number(nums):
    result = len(nums)
    for i, num in enumerate(nums):
        result ^= i ^ num
    return result

# 5. Reverse Bits (LeetCode 190)
def reverse_bits(n):
    result = 0
    for _ in range(32):
        result = (result << 1) | (n & 1)
        n >>= 1
    return result

# 6. Power of Two (LeetCode 231)
def is_power_of_two(n):
    return n > 0 and (n & (n - 1)) == 0

# 7. Single Number II (LeetCode 137)
def single_number_ii(nums):
    ones = twos = 0
    for num in nums:
        ones = (ones ^ num) & ~twos
        twos = (twos ^ num) & ~ones
    return ones

# 8. Bitwise AND of Numbers Range (LeetCode 201)
def range_bitwise_and(left, right):
    shift = 0
    while left != right:
        left >>= 1
        right >>= 1
        shift += 1
    return left << shift

# Test
if __name__ == "__main__":
    print("Single Number:", single_number([4,1,2,1,2]))
    print("Hamming Weight:", hamming_weight(11))
    print("Count Bits:", count_bits(5))
    print("Missing Number:", missing_number([3,0,1]))
    print("Is Power of Two:", is_power_of_two(16))
    print("Range AND:", range_bitwise_and(5, 7))
