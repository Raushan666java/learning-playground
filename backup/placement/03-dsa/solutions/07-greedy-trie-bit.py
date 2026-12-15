"""
Pattern 11-13: Greedy, Trie, Bit Manipulation
Full Python solutions with test cases. Run: python 07-greedy-trie-bit.py
"""

from collections import Counter
import heapq


# ---------- Greedy ----------

def can_jump(nums):
    max_reach = 0
    for i, n in enumerate(nums):
        if i > max_reach:
            return False
        max_reach = max(max_reach, i + n)
    return True


def jump(nums):
    jumps = curr_end = farthest = 0
    for i in range(len(nums) - 1):
        farthest = max(farthest, i + nums[i])
        if i == curr_end:
            jumps += 1
            curr_end = farthest
    return jumps


def erase_overlap_intervals(intervals):
    if not intervals:
        return 0
    intervals.sort(key=lambda x: x[1])
    count = 0
    prev_end = intervals[0][1]
    for start, end in intervals[1:]:
        if start < prev_end:
            count += 1
        else:
            prev_end = end
    return count


def find_min_arrow_shots(points):
    points.sort(key=lambda x: x[1])
    arrows = 1
    end = points[0][1]
    for start, e in points[1:]:
        if start > end:
            arrows += 1
            end = e
    return arrows


def partition_labels(s):
    last = {ch: i for i, ch in enumerate(s)}
    result = []
    start = end = 0
    for i, ch in enumerate(s):
        end = max(end, last[ch])
        if i == end:
            result.append(end - start + 1)
            start = i + 1
    return result


def candy(ratings):
    n = len(ratings)
    candies = [1] * n
    for i in range(1, n):
        if ratings[i] > ratings[i - 1]:
            candies[i] = candies[i - 1] + 1
    for i in range(n - 2, -1, -1):
        if ratings[i] > ratings[i + 1]:
            candies[i] = max(candies[i], candies[i + 1] + 1)
    return sum(candies)


def two_city_scheduling(costs):
    costs.sort(key=lambda x: x[0] - x[1])
    n = len(costs) // 2
    return sum(costs[i][0] for i in range(n)) + sum(costs[i][1] for i in range(n, 2 * n))


def min_meeting_rooms(intervals):
    if not intervals:
        return 0
    intervals.sort(key=lambda x: x[0])
    heap = []
    for start, end in intervals:
        if heap and heap[0] <= start:
            heapq.heapreplace(heap, end)
        else:
            heapq.heappush(heap, end)
    return len(heap)


# ---------- Trie ----------

class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        node = self.root
        for ch in word:
            node = node.children.setdefault(ch, TrieNode())
        node.is_end = True

    def search(self, word):
        node = self._find(word)
        return node is not None and node.is_end

    def starts_with(self, prefix):
        return self._find(prefix) is not None

    def _find(self, word):
        node = self.root
        for ch in word:
            if ch not in node.children:
                return None
            node = node.children[ch]
        return node


class WordDictionary:
    def __init__(self):
        self.root = TrieNode()

    def add_word(self, word):
        node = self.root
        for ch in word:
            node = node.children.setdefault(ch, TrieNode())
        node.is_end = True

    def search(self, word):
        def dfs(node, i):
            if i == len(word):
                return node.is_end
            ch = word[i]
            if ch == '.':
                return any(dfs(child, i + 1) for child in node.children.values())
            if ch in node.children:
                return dfs(node.children[ch], i + 1)
            return False

        return dfs(self.root, 0)


# ---------- Bit Manipulation ----------

def single_number(nums):
    result = 0
    for n in nums:
        result ^= n
    return result


def hamming_weight(n):
    count = 0
    while n:
        n &= (n - 1)
        count += 1
    return count


def reverse_bits(n):
    result = 0
    for _ in range(32):
        result = (result << 1) | (n & 1)
        n >>= 1
    return result


def missing_number(nums):
    n = len(nums)
    return n * (n + 1) // 2 - sum(nums)


def is_power_of_two(n):
    return n > 0 and (n & (n - 1)) == 0


def get_sum(a, b):
    mask = 0xFFFFFFFF
    while b != 0:
        a, b = (a ^ b) & mask, ((a & b) << 1) & mask
    return a if a <= 0x7FFFFFFF else ~(a ^ mask)


def count_bits(n):
    dp = [0] * (n + 1)
    for i in range(1, n + 1):
        dp[i] = dp[i >> 1] + (i & 1)
    return dp


if __name__ == "__main__":
    assert can_jump([2, 3, 1, 1, 4]) is True
    assert jump([2, 3, 1, 1, 4]) == 2
    assert erase_overlap_intervals([[1, 2], [2, 3], [3, 4], [1, 3]]) == 1
    assert find_min_arrow_shots([[10, 16], [2, 8], [1, 6], [7, 12]]) == 2
    assert partition_labels("ababcbacadefegdehijhklij") == [9, 7, 8]
    assert candy([1, 0, 2]) == 5
    assert two_city_scheduling([[10, 20], [30, 200], [400, 50], [30, 20]]) == 110
    assert min_meeting_rooms([[0, 30], [5, 10], [15, 20]]) == 2

    trie = Trie()
    trie.insert("apple")
    assert trie.search("apple") is True
    assert trie.search("app") is False
    assert trie.starts_with("app") is True

    wd = WordDictionary()
    wd.add_word("bad")
    wd.add_word("dad")
    assert wd.search("pad") is False
    assert wd.search(".ad") is True
    assert wd.search("b..") is True

    assert single_number([4, 1, 2, 1, 2]) == 4
    assert hamming_weight(11) == 3
    assert reverse_bits(43261596) == 964176192
    assert missing_number([3, 0, 1]) == 2
    assert is_power_of_two(16) is True
    assert get_sum(2, 3) == 5
    assert count_bits(5) == [0, 1, 1, 2, 1, 2]
    print("Patterns 11-13: ALL TESTS PASSED")
