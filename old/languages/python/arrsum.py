arr = [3, 5, 2, 8, 11]
target = 10

# naives approach o(n^2) time and o(1) space
# for i in arr:
#     for j in arr:
#         if i + j == target:
#             print(i, j)

#professional approach o(n) time -> o(1) space
def two_sum(arr, target):
    seen = {} # takes O(1) space on average
    for num in arr: # takes O(n) time
        need = target - num        # who completes me?
        if need in seen: # takes O(1) time
            return need, num       # found the pair!
        seen[num] = True           # remember I saw this one
    return None

print(two_sum(arr, target))