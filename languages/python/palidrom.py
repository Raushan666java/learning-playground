def is_palindrome_num(n):
    original = n
    rev = 0
    while n > 0:
        rev = rev * 10 + (n % 10)   # peel last digit, add to front
        n //= 10                    # drop the last digit
    return original == rev

print(is_palindrome_num(12321))

# you run the trace for 12321. Show me the rev and n values for each step, like I just did. 5 steps.
# Step 1:
# rev = 0 * 10 + (12321 % 10) = 1
# n = 12321 // 10 = 1232

# Step 2:
# rev = 1 * 10 + (1232 % 10) = 12
# n = 1232 // 10 = 123

# Step 3:
# rev = 12 * 10 + (123 % 10) = 123
# n = 123 // 10 = 12

# Step 4:
# rev = 123 * 10 + (12 % 10) = 1232
# n = 12 // 10 = 1

# Step 5:
# rev = 1232 * 10 + (1 % 10) = 12321
# n = 1 // 10 = 0

# After loop:
# original == rev (12321 == 12321) -> True