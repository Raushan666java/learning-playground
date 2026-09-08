# Sorting & Searching — DSA Fundamentals

---

## Learning Objectives
- Master Sorting algorithms (Bubble, Selection, Merge, Quick)
- Learn Binary Search and variations
- Understand Time Complexity comparison
- Practice with real interview problems

---

## 1. Sorting Algorithms

### Bubble Sort
```
Repeatedly swap adjacent elements if they are in wrong order

[5, 3, 8, 1, 2]
 ↓
[3, 5, 8, 1, 2]  → Swap 5, 3
[3, 5, 1, 8, 2]  → Swap 8, 1
[3, 5, 1, 2, 8]  → Swap 8, 2
...repeat
```

```python
def bubble_sort(arr):
    n = len(arr)
    
    for i in range(n):
        swapped = False
        
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        
        if not swapped:
            break
    
    return arr

print(bubble_sort([5, 3, 8, 1, 2]))  # [1, 2, 3, 5, 8]
```

**Time Complexity:** O(n²)

---

### Selection Sort
```
Find minimum element and place at beginning

[5, 3, 8, 1, 2]
 ↓
[1, 3, 8, 5, 2]  → Found 1, swap with 5
[1, 2, 8, 5, 3]  → Found 2, swap with 3
...repeat
```

```python
def selection_sort(arr):
    n = len(arr)
    
    for i in range(n):
        min_idx = i
        
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    
    return arr

print(selection_sort([5, 3, 8, 1, 2]))  # [1, 2, 3, 5, 8]
```

**Time Complexity:** O(n²)

---

### Merge Sort
```
Divide array into halves, sort each half, merge

[5, 3, 8, 1, 2]
     ↓
[5, 3] [8, 1, 2]
  ↓       ↓
[3, 5] [1, 2, 8]
  ↓       ↓
    [1, 2, 3, 5, 8]
```

```python
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    
    return merge(left, right)

def merge(left, right):
    result = []
    i = j = 0
    
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    
    result.extend(left[i:])
    result.extend(right[j:])
    
    return result

print(merge_sort([5, 3, 8, 1, 2]))  # [1, 2, 3, 5, 8]
```

**Time Complexity:** O(n log n)

---

### Quick Sort
```
Choose pivot, partition around pivot, sort partitions

[5, 3, 8, 1, 2]
     ↓
Pivot = 5
[3, 1, 2] [5] [8]
     ↓
[1, 2, 3] [5] [8]
```

```python
def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    
    return quick_sort(left) + middle + quick_sort(right)

print(quick_sort([5, 3, 8, 1, 2]))  # [1, 2, 3, 5, 8]
```

**Time Complexity:** O(n log n) average, O(n²) worst

---

## 2. Sorting Comparison

| Algorithm | Best | Average | Worst | Space |
|-----------|------|---------|-------|-------|
| Bubble | O(n) | O(n²) | O(n²) | O(1) |
| Selection | O(n²) | O(n²) | O(n²) | O(1) |
| Merge | O(n log n) | O(n log n) | O(n log n) | O(n) |
| Quick | O(n log n) | O(n log n) | O(n²) | O(log n) |

---

## 3. Binary Search

### What is Binary Search?
```
Search in sorted array by dividing in half

[1, 2, 3, 4, 5, 6, 7, 8, 9]
          ↑
       middle

If target < middle → search left
If target > middle → search right
```

### Basic Implementation
```python
def binary_search(arr, target):
    left = 0
    right = len(arr) - 1
    
    while left <= right:
        mid = (left + right) // 2
        
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    
    return -1

arr = [1, 2, 3, 4, 5, 6, 7, 8, 9]
print(binary_search(arr, 5))  # 4
print(binary_search(arr, 10))  # -1
```

**Time Complexity:** O(log n)

---

### Recursive Implementation
```python
def binary_search_recursive(arr, target, left, right):
    if left > right:
        return -1
    
    mid = (left + right) // 2
    
    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return binary_search_recursive(arr, target, mid + 1, right)
    else:
        return binary_search_recursive(arr, target, left, mid - 1)

arr = [1, 2, 3, 4, 5, 6, 7, 8, 9]
print(binary_search_recursive(arr, 5, 0, len(arr) - 1))  # 4
```

---

## 4. Binary Search Variations

### First Occurrence
```python
def first_occurrence(arr, target):
    left = 0
    right = len(arr) - 1
    result = -1
    
    while left <= right:
        mid = (left + right) // 2
        
        if arr[mid] == target:
            result = mid
            right = mid - 1
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    
    return result

arr = [1, 2, 2, 2, 3, 4, 5]
print(first_occurrence(arr, 2))  # 1
```

### Last Occurrence
```python
def last_occurrence(arr, target):
    left = 0
    right = len(arr) - 1
    result = -1
    
    while left <= right:
        mid = (left + right) // 2
        
        if arr[mid] == target:
            result = mid
            left = mid + 1
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    
    return result

arr = [1, 2, 2, 2, 3, 4, 5]
print(last_occurrence(arr, 2))  # 3
```

### Search Insert Position
```python
def search_insert(arr, target):
    left = 0
    right = len(arr) - 1
    
    while left <= right:
        mid = (left + right) // 2
        
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    
    return left

arr = [1, 3, 5, 6]
print(search_insert(arr, 5))  # 2
print(search_insert(arr, 2))  # 1
```

---

## 5. Interview Problems

### Problem 1: Find Minimum in Rotated Sorted Array
```python
def find_min(nums):
    left = 0
    right = len(nums) - 1
    
    while left < right:
        mid = (left + right) // 2
        
        if nums[mid] > nums[right]:
            left = mid + 1
        else:
            right = mid
    
    return nums[left]

print(find_min([4, 5, 6, 7, 0, 1, 2]))  # 0
```

### Problem 2: Search in Rotated Sorted Array
```python
def search(nums, target):
    left = 0
    right = len(nums) - 1
    
    while left <= right:
        mid = (left + right) // 2
        
        if nums[mid] == target:
            return mid
        
        if nums[left] <= nums[mid]:
            if nums[left] <= target < nums[mid]:
                right = mid - 1
            else:
                left = mid + 1
        else:
            if nums[mid] < target <= nums[right]:
                left = mid + 1
            else:
                right = mid - 1
    
    return -1

print(search([4, 5, 6, 7, 0, 1, 2], 0))  # 4
```

### Problem 3: Kth Largest Element
```python
def find_kth_largest(nums, k):
    nums.sort(reverse=True)
    return nums[k - 1]

print(find_kth_largest([3, 2, 1, 5, 6, 4], 2))  # 5
```

---

## 6. Interview Questions

### Q1: When to use binary search?
**Answer:** When array is sorted and you need O(log n) search.

### Q2: What is the difference between merge sort and quick sort?
**Answer:**
- Merge: Stable, O(n log n) guaranteed, O(n) space
- Quick: In-place, O(n log n) average, O(n²) worst

### Q3: Why is binary search faster than linear search?
**Answer:** Binary search eliminates half the remaining elements each step.

### Q4: What is the time complexity of binary search?
**Answer:** O(log n)

### Q5: Can binary search be used on unsorted array?
**Answer:** No, array must be sorted.

---

## 7. Summary

| Algorithm | Time | Space | Stable |
|-----------|------|-------|--------|
| Bubble | O(n²) | O(1) | Yes |
| Selection | O(n²) | O(1) | No |
| Merge | O(n log n) | O(n) | Yes |
| Quick | O(n log n) | O(log n) | No |
| Binary Search | O(log n) | O(1) | - |

---

## Next: Dynamic Programming
We'll cover memoization, tabulation, and classic DP problems.
