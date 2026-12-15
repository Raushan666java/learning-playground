def binary_search(arr, target):
    low, high = 0, len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1      # go right — need bigger
        else:
            high = mid - 1     # go left — need smaller
    return -1

print(binary_search([1, 3, 5, 7, 9], 7)) 


# binary_search([2, 4, 6, 8, 10, 12], 10)
# Give me: low, high, mid, and what happens each step, until found. 6-step trace max. write

# Step 1: low = 0, high = 5, mid = 2, arr[mid] = 6, target = 10. arr[mid] < target → low = 3
# Step 2: low = 3, high = 5, mid = 4, arr[mid] = 10, target = 10. arr[mid] == target → return 4
# Step 3: low = 4, high = 5, mid = 4, arr[mid] = 10, target = 10. arr[mid] == target → return 4
# Step 4: low = 5, high = 5, mid = 5, arr[mid] = 10, target = 10. arr[mid] == target → return 5

