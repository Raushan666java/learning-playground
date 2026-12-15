def max_subarray(nums):
    carry = 0
    best = float("-inf")   # smallest possible number, so first comparison always wins
    for n in nums:
        carry = max(n, carry + n)   # KEEP (extend) or DROP (restart at n)
        best = max(best, carry)     # best only ever goes UP
    return best


# --- verification: the three confirmed walks ---
print(max_subarray([1, -3, 2, 1, -5, 2, 3]))  # 5
print(max_subarray([-2, -3, -1]))              # -1
print(max_subarray([2, 3, -5, 4, 1]))          # 5

# --- edge cases an interviewer will ask about ---
print(max_subarray([]))                        # -inf  (no valid subarray)
print(max_subarray([7]))                       # 7
print(max_subarray([-5, -2, -9]))              # -2  (best single, not the sum)