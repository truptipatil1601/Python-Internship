
# PYTHON CODING INTERVIEW QUESTIONS (1-40)


import heapq
from collections import Counter, defaultdict, OrderedDict


#1. Find the second-largest unique element without sort() or max()

def second_largest(arr):
    largest = second = None
    for num in set(arr):
        if largest is None or num > largest:
            second = largest
            largest = num
        elif second is None or num > second:
            second = num
    return second

print("#1:", second_largest([10, 20, 5, 8, 20, 15]))


#2. Find all pairs whose sum equals target

def find_pairs(arr, target):
    seen = set()
    pairs = set()
    for num in arr:
        complement = target - num
        if complement in seen:
            pairs.add(tuple(sorted((num, complement))))
        seen.add(num)
    return list(pairs)

print("#2:", find_pairs([2, 4, 3, 5, 7, 8], 7))


#3. Move all zeros to the end

def move_zeros(arr):
    result = [x for x in arr if x != 0]
    result += [0] * (len(arr) - len(result))
    return result

print("#3:", move_zeros([0, 1, 0, 3, 12]))


#4. Find the missing number from 1 to N

def missing_number(arr, n):
    return n * (n + 1) // 2 - sum(arr)

print("#4:", missing_number([1, 2, 4, 5], 5))


#5. Find duplicate elements without nested loops

def find_duplicates(arr):
    seen = set()
    duplicates = set()
    for num in arr:
        if num in seen:
            duplicates.add(num)
        else:
            seen.add(num)
    return list(duplicates)

print("#5:", find_duplicates([1, 2, 3, 2, 4, 5, 1]))


#6. Find the first non-repeating character

def first_non_repeating(s):
    count = Counter(s)
    for ch in s:
        if count[ch] == 1:
            return ch
    return None

print("#6:", first_non_repeating("swiss"))


#7. Check whether two strings are anagrams without sorted()

def are_anagrams(s1, s2):
    if len(s1) != len(s2):
        return False
    count = {}
    for ch in s1:
        count[ch] = count.get(ch, 0) + 1
    for ch in s2:
        if ch not in count:
            return False
        count[ch] -= 1
        if count[ch] < 0:
            return False
    return True

print("#7:", are_anagrams("listen", "silent"))


#8. Merge two sorted arrays without sort()

def merge_arrays(a, b):
    i = j = 0
    result = []
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            result.append(a[i])
            i += 1
        else:
            result.append(b[j])
            j += 1
    result.extend(a[i:])
    result.extend(b[j:])
    return result

print("#8:", merge_arrays([1, 3, 5], [2, 4, 6]))


#9. Rotate an array to the right by K positions

def rotate_array(arr, k):
    if not arr:
        return arr
    k %= len(arr)
    return arr[-k:] + arr[:-k] if k else arr

print("#9:", rotate_array([1, 2, 3, 4, 5], 2))


#10. Find intersection including duplicate occurrences

def intersection(a, b):
    count = Counter(a)
    result = []
    for num in b:
        if count[num] > 0:
            result.append(num)
            count[num] -= 1
    return result

print("#10:", intersection([1, 2, 2, 3], [2, 2, 2, 3]))


#11. Maximum sum of a contiguous subarray

def max_subarray(arr):
    current = best = arr[0]
    for num in arr[1:]:
        current = max(num, current + num)
        best = max(best, current)
    return best

print("#11:", max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]))


#12. Longest substring without repeating characters

def longest_substring(s):
    seen = {}
    left = longest = 0
    for right, ch in enumerate(s):
        if ch in seen and seen[ch] >= left:
            left = seen[ch] + 1
        seen[ch] = right
        longest = max(longest, right - left + 1)
    return longest

print("#12:", longest_substring("abcabcbb"))


#13. Longest common prefix

def longest_common_prefix(words):
    if not words:
        return ""
    prefix = words[0]
    for word in words[1:]:
        while not word.startswith(prefix):
            prefix = prefix[:-1]
            if not prefix:
                return ""
    return prefix

print("#13:", longest_common_prefix(["flower", "flow", "flight"]))


#14. Group strings into anagram groups

def group_anagrams(words):
    groups = defaultdict(list)
    for word in words:
        groups[tuple(sorted(word))].append(word)
    return list(groups.values())

print("#14:", group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))


#15. Find Kth largest element in an unsorted array

def kth_largest(arr, k):
    if k < 1 or k > len(arr):
        raise ValueError("Invalid k")
    return heapq.nlargest(k, arr)[-1]

print("#15:", kth_largest([3, 2, 1, 5, 6, 4], 2))


#16. Check balanced parentheses using stack

def balanced_parentheses(s):
    stack = []
    pairs = {')': '(', '}': '{', ']': '['}
    for ch in s:
        if ch in "({[":
            stack.append(ch)
        elif ch in ")}]":
            if not stack or stack.pop() != pairs[ch]:
                return False
    return len(stack) == 0

print("#16:", balanced_parentheses("{[()]}"))


#17. Find all subarrays whose sum equals target

def subarrays_sum(arr, target):
    result = []
    for i in range(len(arr)):
        total = 0
        for j in range(i, len(arr)):
            total += arr[j]
            if total == target:
                result.append(arr[i:j + 1])
    return result

print("#17:", subarrays_sum([1, 2, 3, 2, 1], 5))


#18. Merge overlapping intervals

def merge_intervals(intervals):
    if not intervals:
        return []
    intervals = sorted(intervals)
    result = [intervals[0][:]]
    for start, end in intervals[1:]:
        if start <= result[-1][1]:
            result[-1][1] = max(result[-1][1], end)
        else:
            result.append([start, end])
    return result

print("#18:", merge_intervals([[1, 3], [2, 6], [8, 10], [15, 18]]))


#19. Search in a rotated sorted array

def search_rotated(arr, target):
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        if arr[left] <= arr[mid]:
            if arr[left] <= target < arr[mid]:
                right = mid - 1
            else:
                left = mid + 1
        else:
            if arr[mid] < target <= arr[right]:
                left = mid + 1
            else:
                right = mid - 1
    return -1

print("#19:", search_rotated([4, 5, 6, 7, 0, 1, 2], 0))


#20. Longest consecutive sequence

def longest_consecutive(arr):
    nums = set(arr)
    longest = 0
    for num in nums:
        if num - 1 not in nums:
            current = num
            length = 1
            while current + 1 in nums:
                current += 1
                length += 1
            longest = max(longest, length)
    return longest

print("#20:", longest_consecutive([100, 4, 200, 1, 3, 2]))


#21. Find trapped rainwater

def trapped_water(height):
    left, right = 0, len(height) - 1
    left_max = right_max = water = 0
    while left < right:
        if height[left] < height[right]:
            left_max = max(left_max, height[left])
            water += left_max - height[left]
            left += 1
        else:
            right_max = max(right_max, height[right])
            water += right_max - height[right]
            right -= 1
    return water

print("#21:", trapped_water([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]))


#22. Median of two sorted arrays in O(log(m+n)) time

def median_sorted_arrays(a, b):
    if len(a) > len(b):
        return median_sorted_arrays(b, a)
    if not a and not b:
        raise ValueError("Both arrays are empty")

    m, n = len(a), len(b)
    low, high = 0, m

    while low <= high:
        i = (low + high) // 2
        j = (m + n + 1) // 2 - i

        left_a = float('-inf') if i == 0 else a[i - 1]
        right_a = float('inf') if i == m else a[i]
        left_b = float('-inf') if j == 0 else b[j - 1]
        right_b = float('inf') if j == n else b[j]

        if left_a <= right_b and left_b <= right_a:
            if (m + n) % 2:
                return max(left_a, left_b)
            return (max(left_a, left_b) + min(right_a, right_b)) / 2
        elif left_a > right_b:
            high = i - 1
        else:
            low = i + 1

    raise ValueError("Arrays must be sorted")

print("#22:", median_sorted_arrays([1, 3], [2]))


#23. Maximum product of a contiguous subarray

def max_product(arr):
    maximum = minimum = result = arr[0]
    for num in arr[1:]:
        if num < 0:
            maximum, minimum = minimum, maximum
        maximum = max(num, maximum * num)
        minimum = min(num, minimum * num)
        result = max(result, maximum)
    return result

print("#23:", max_product([2, 3, -2, 4]))


#24. Smallest missing positive integer

def first_missing_positive(arr):
    nums = set(arr)
    num = 1
    while num in nums:
        num += 1
    return num

print("#24:", first_missing_positive([3, 4, -1, 1]))


#25. Count subarrays whose sum equals K

def count_subarrays(arr, k):
    count = {0: 1}
    total = answer = 0
    for num in arr:
        total += num
        answer += count.get(total - k, 0)
        count[total] = count.get(total, 0) + 1
    return answer

print("#25:", count_subarrays([1, 1, 1], 2))


#26. Longest increasing subsequence

def longest_increasing_subsequence(arr):
    if not arr:
        return []
    dp = [1] * len(arr)
    previous = [-1] * len(arr)

    for i in range(len(arr)):
        for j in range(i):
            if arr[j] < arr[i] and dp[j] + 1 > dp[i]:
                dp[i] = dp[j] + 1
                previous[i] = j

    index = dp.index(max(dp))
    result = []
    while index != -1:
        result.append(arr[index])
        index = previous[index]
    return result[::-1]

print("#26:", longest_increasing_subsequence([10, 9, 2, 5, 3, 7, 101, 18]))


#27. Coin Change using Dynamic Programming

def coin_change(coins, amount):
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    for coin in coins:
        for i in range(coin, amount + 1):
            dp[i] = min(dp[i], dp[i - coin] + 1)
    return dp[amount] if dp[amount] != float('inf') else -1

print("#27:", coin_change([1, 2, 5], 11))


#28. Word Break using Dynamic Programming

def word_break(s, word_dict):
    words = set(word_dict)
    dp = [False] * (len(s) + 1)
    dp[0] = True
    for i in range(1, len(s) + 1):
        for j in range(i):
            if dp[j] and s[j:i] in words:
                dp[i] = True
                break
    return dp[len(s)]

print("#28:", word_break("leetcode", ["leet", "code"]))


#29. Minimum jumps to reach the last index

def min_jumps(arr):
    n = len(arr)
    if n <= 1:
        return 0
    if arr[0] == 0:
        return -1

    jumps = current_end = farthest = 0

    for i in range(n - 1):
        farthest = max(farthest, i + arr[i])
        if i == current_end:
            if farthest == current_end:
                return -1
            jumps += 1
            current_end = farthest
            if current_end >= n - 1:
                return jumps
    return -1

print("#29:", min_jumps([2, 3, 1, 1, 4]))


#30. Maximum profit with multiple stock transactions

def max_profit(prices):
    profit = 0
    for i in range(1, len(prices)):
        if prices[i] > prices[i - 1]:
            profit += prices[i] - prices[i - 1]
    return profit

print("#30:", max_profit([7, 1, 5, 3, 6, 4]))


#31. LRU Cache with O(1) get() and put()

class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.cache = OrderedDict()

    def get(self, key):
        if key not in self.cache:
            return -1
        self.cache.move_to_end(key)
        return self.cache[key]

    def put(self, key, value):
        if self.capacity <= 0:
            return
        if key in self.cache:
            self.cache.move_to_end(key)
        self.cache[key] = value
        if len(self.cache) > self.capacity:
            self.cache.popitem(last=False)


cache = LRUCache(2)
cache.put(1, 10)
cache.put(2, 20)
print("#31:", cache.get(1))
cache.put(3, 30)
print("    ", cache.get(2))


#32. Min Stack with O(1) operations

class MinStack:
    def __init__(self):
        self.stack = []
        self.min_stack = []

    def push(self, val):
        self.stack.append(val)
        if not self.min_stack or val <= self.min_stack[-1]:
            self.min_stack.append(val)

    def pop(self):
        if not self.stack:
            return None
        val = self.stack.pop()
        if val == self.min_stack[-1]:
            self.min_stack.pop()
        return val

    def top(self):
        return self.stack[-1] if self.stack else None

    def getMin(self):
        return self.min_stack[-1] if self.min_stack else None


s = MinStack()
s.push(5)
s.push(2)
s.push(8)
print("#32:", s.getMin())
s.pop()
print("    ", s.top())


#33. Count number of islands using DFS

def count_islands(grid):
    if not grid:
        return 0
    rows, cols = len(grid), len(grid[0])
    visited = set()

    def dfs(r, c):
        if (r < 0 or r >= rows or c < 0 or c >= cols
                or grid[r][c] != '1' or (r, c) in visited):
            return
        visited.add((r, c))
        dfs(r + 1, c)
        dfs(r - 1, c)
        dfs(r, c + 1)
        dfs(r, c - 1)

    islands = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == '1' and (r, c) not in visited:
                islands += 1
                dfs(r, c)
    return islands


grid = [
    ['1', '1', '0', '0'],
    ['1', '0', '0', '1'],
    ['0', '0', '1', '1'],
    ['0', '0', '0', '0']
]
print("#33:", count_islands(grid))


#34. Dijkstra's shortest path algorithm

def dijkstra(graph, start):
    distances = {node: float('inf') for node in graph}
    distances[start] = 0
    pq = [(0, start)]

    while pq:
        distance, node = heapq.heappop(pq)
        if distance > distances[node]:
            continue
        for neighbor, weight in graph[node]:
            new_distance = distance + weight
            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                heapq.heappush(pq, (new_distance, neighbor))
    return distances


graph = {
    'A': [('B', 4), ('C', 2)],
    'B': [('A', 4), ('C', 1), ('D', 5)],
    'C': [('A', 2), ('B', 1), ('D', 8)],
    'D': [('B', 5), ('C', 8)]
}
print("#34:", dijkstra(graph, 'A'))


#35. Detect cycles in directed and undirected graphs

def directed_cycle(graph):
    visited = set()
    path = set()

    def dfs(node):
        visited.add(node)
        path.add(node)
        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                if dfs(neighbor):
                    return True
            elif neighbor in path:
                return True
        path.remove(node)
        return False

    for node in graph:
        if node not in visited and dfs(node):
            return True
    return False


def undirected_cycle(graph):
    visited = set()

    def dfs(node, parent):
        visited.add(node)
        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                if dfs(neighbor, node):
                    return True
            elif neighbor != parent:
                return True
        return False

    for node in graph:
        if node not in visited and dfs(node, None):
            return True
    return False


directed = {0: [1], 1: [2], 2: [0]}
undirected = {0: [1, 2], 1: [0], 2: [0]}

print("#35 Directed:", directed_cycle(directed))
print("    Undirected:", undirected_cycle(undirected))


#36. Topological sorting using DFS

def topological_sort(graph):
    visited = set()
    active = set()
    result = []

    def dfs(node):
        if node in active:
            raise ValueError("Graph contains a cycle")
        if node in visited:
            return
        active.add(node)
        for neighbor in graph.get(node, []):
            dfs(neighbor)
        active.remove(node)
        visited.add(node)
        result.append(node)

    for node in graph:
        dfs(node)
    return result[::-1]


graph = {
    5: [2, 0],
    4: [0, 1],
    2: [3],
    3: [1],
    0: [],
    1: []
}
print("#36:", topological_sort(graph))


#37. N-Queens problem using backtracking

def solve_n_queens(n):
    result = []
    board = [-1] * n

    def backtrack(row, cols, diag1, diag2):
        if row == n:
            result.append(board.copy())
            return
        for col in range(n):
            if col in cols or row-col in diag1 or row+col in diag2:
                continue
            board[row] = col
            backtrack(row + 1, cols | {col},
                      diag1 | {row-col}, diag2 | {row+col})
            board[row] = -1

    backtrack(0, set(), set(), set())
    return result


solutions = solve_n_queens(4)
print("#37: Total solutions:", len(solutions))
for solution in solutions:
    for col in solution:
        print("." * col + "Q" + "." * (4-col-1))
    print()


#38. Generate all permutations without duplicates

def permutations(arr):
    result = []

    def backtrack(path, remaining):
        if not remaining:
            result.append(path)
            return
        for i in range(len(remaining)):
            if i > 0 and remaining[i] == remaining[i - 1]:
                continue
            backtrack(path + [remaining[i]],
                      remaining[:i] + remaining[i + 1:])

    backtrack([], sorted(arr))
    return result

print("#38:", permutations([1, 2, 2]))


#39. Serialize and deserialize a binary tree

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def serialize(root):
    values = []

    def dfs(node):
        if node is None:
            values.append("#")
            return
        values.append(str(node.val))
        dfs(node.left)
        dfs(node.right)

    dfs(root)
    return ",".join(values)


def deserialize(data):
    values = iter(data.split(","))

    def dfs():
        val = next(values)
        if val == "#":
            return None
        node = TreeNode(int(val))
        node.left = dfs()
        node.right = dfs()
        return node

    return dfs()


root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
root.right.left = TreeNode(4)
root.right.right = TreeNode(5)

encoded = serialize(root)
decoded = deserialize(encoded)
print("#39 Serialized:", encoded)
print("    Deserialized root:", decoded.val)


#40. Lowest Common Ancestor in a Binary Tree

def lowest_common_ancestor(root, p, q):
    if root is None or root is p or root is q:
        return root

    left = lowest_common_ancestor(root.left, p, q)
    right = lowest_common_ancestor(root.right, p, q)

    if left and right:
        return root
    return left if left else right


root = TreeNode(3)
root.left = TreeNode(5)
root.right = TreeNode(1)
root.left.left = TreeNode(6)
root.left.right = TreeNode(2)
root.right.left = TreeNode(0)
root.right.right = TreeNode(8)

p = root.left
q = root.right

answer = lowest_common_ancestor(root, p, q)
print("#40:", answer.val if answer else None)



