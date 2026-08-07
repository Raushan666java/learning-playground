"""
Pattern 2-3: Hashing, Linked Lists
Full Python solutions with test cases. Run: python 02-hashing-linked-lists.py
"""

from collections import Counter, defaultdict
import heapq


# ---------- Hashing ----------

def two_sum(nums, target):
    seen = {}
    for i, n in enumerate(nums):
        complement = target - n
        if complement in seen:
            return [seen[complement], i]
        seen[n] = i
    return []


def contains_duplicate(nums):
    return len(nums) != len(set(nums))


def top_k_frequent(nums, k):
    count = Counter(nums)
    return heapq.nlargest(k, count.keys(), key=count.get)


def longest_consecutive(nums):
    num_set = set(nums)
    best = 0
    for n in num_set:
        if n - 1 not in num_set:
            length = 1
            while n + length in num_set:
                length += 1
            best = max(best, length)
    return best


def is_isomorphic(s, t):
    map_st, map_ts = {}, {}
    for a, b in zip(s, t):
        if a in map_st and map_st[a] != b:
            return False
        if b in map_ts and map_ts[b] != a:
            return False
        map_st[a] = b
        map_ts[b] = a
    return True


def is_anagram(s, t):
    return Counter(s) == Counter(t)


def find_all_duplicates(nums):
    result = []
    for n in nums:
        idx = abs(n) - 1
        if nums[idx] < 0:
            result.append(abs(n))
        nums[idx] = -nums[idx]
    return result


def four_sum_count(A, B, C, D):
    sums_ab = defaultdict(int)
    for a in A:
        for b in B:
            sums_ab[a + b] += 1
    count = 0
    for c in C:
        for d in D:
            count += sums_ab[-(c + d)]
    return count


# ---------- Linked Lists ----------

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def to_list(arr):
    dummy = ListNode()
    curr = dummy
    for v in arr:
        curr.next = ListNode(v)
        curr = curr.next
    return dummy.next


def from_list(head):
    result = []
    while head:
        result.append(head.val)
        head = head.next
    return result


def reverse_list(head):
    prev, curr = None, head
    while curr:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt
    return prev


def merge_two_lists(l1, l2):
    dummy = ListNode()
    tail = dummy
    while l1 and l2:
        if l1.val <= l2.val:
            tail.next = l1
            l1 = l1.next
        else:
            tail.next = l2
            l2 = l2.next
        tail = tail.next
    tail.next = l1 or l2
    return dummy.next


def has_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            return True
    return False


def detect_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            ptr = head
            while ptr != slow:
                ptr = ptr.next
                slow = slow.next
            return ptr
    return None


def remove_nth_from_end(head, n):
    dummy = ListNode(0, head)
    fast = slow = dummy
    for _ in range(n):
        fast = fast.next
    while fast.next:
        fast = fast.next
        slow = slow.next
    slow.next = slow.next.next
    return dummy.next


def add_two_numbers(l1, l2):
    dummy = ListNode()
    curr = dummy
    carry = 0
    while l1 or l2 or carry:
        v1 = l1.val if l1 else 0
        v2 = l2.val if l2 else 0
        total = v1 + v2 + carry
        carry = total // 10
        curr.next = ListNode(total % 10)
        curr = curr.next
        l1 = l1.next if l1 else None
        l2 = l2.next if l2 else None
    return dummy.next


def merge_k_lists(lists):
    heap = [(node.val, i, node) for i, node in enumerate(lists) if node]
    heapq.heapify(heap)
    dummy = ListNode()
    curr = dummy
    while heap:
        val, i, node = heapq.heappop(heap)
        curr.next = node
        curr = curr.next
        if node.next:
            heapq.heappush(heap, (node.next.val, i, node.next))
    return dummy.next


def reorder_list(head):
    if not head:
        return
    slow = fast = head
    while fast.next and fast.next.next:
        slow = slow.next
        fast = fast.next.next
    second = slow.next
    slow.next = None
    prev = None
    while second:
        nxt = second.next
        second.next = prev
        prev = second
        second = nxt
    first, second = head, prev
    while second:
        n1, n2 = first.next, second.next
        first.next = second
        second.next = n1
        first, second = n1, n2
    return head


def middle_node(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow


if __name__ == "__main__":
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    assert contains_duplicate([1, 2, 3, 1]) is True
    assert top_k_frequent([1, 1, 1, 2, 2, 3], 2) == [1, 2]
    assert longest_consecutive([100, 4, 200, 1, 3, 2]) == 4
    assert is_isomorphic("egg", "add") is True
    assert is_anagram("anagram", "nagaram") is True
    assert find_all_duplicates([4, 3, 2, 7, 8, 2, 3, 1]) == [2, 3]
    assert four_sum_count([1, 2], [-2, -1], [-1, 2], [0, 2]) == 2

    assert from_list(reverse_list(to_list([1, 2, 3, 4]))) == [4, 3, 2, 1]
    assert from_list(merge_two_lists(to_list([1, 2, 4]), to_list([1, 3, 4]))) == [1, 1, 2, 3, 4, 4]

    cycle = to_list([3, 2, 0, -4])
    tail = cycle
    while tail.next:
        tail = tail.next
    tail.next = cycle.next
    assert has_cycle(cycle) is True
    assert detect_cycle(cycle) is cycle.next

    assert from_list(remove_nth_from_end(to_list([1, 2, 3, 4, 5]), 2)) == [1, 2, 3, 5]
    assert from_list(add_two_numbers(to_list([2, 4, 3]), to_list([5, 6, 4]))) == [7, 0, 8]
    assert from_list(merge_k_lists([to_list([1, 4, 5]), to_list([1, 3, 4]), to_list([2, 6])])) == [1, 1, 2, 3, 4, 4, 5, 6]

    reordered = reorder_list(to_list([1, 2, 3, 4]))
    assert from_list(reordered) == [1, 4, 2, 3]
    assert middle_node(to_list([1, 2, 3, 4, 5])).val == 3
    print("Patterns 2-3: ALL TESTS PASSED")
