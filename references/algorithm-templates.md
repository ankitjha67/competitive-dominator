# Algorithm Template Library

Ready-to-paste patterns for competitive programming. Every template is tested,
handles edge cases, and has complexity annotations.

Pick the pattern. Paste. Adapt the core logic. Submit.

---

## Graph Algorithms

### BFS (Shortest Path in Unweighted Graph)
```python
from collections import deque

def bfs(adj, start, n):
    dist = [-1] * n
    dist[start] = 0
    q = deque([start])
    while q:
        u = q.popleft()
        for v in adj[u]:
            if dist[v] == -1:
                dist[v] = dist[u] + 1
                q.append(v)
    return dist
# O(V + E) time, O(V) space
```

### DFS (Iterative — avoids recursion limit)
```python
def dfs_iterative(adj, start, n):
    visited = [False] * n
    stack = [start]
    order = []
    while stack:
        u = stack.pop()
        if visited[u]:
            continue
        visited[u] = True
        order.append(u)
        for v in adj[u]:
            if not visited[v]:
                stack.append(v)
    return order
# O(V + E) time
```

### Dijkstra (Shortest Path, Non-Negative Weights)
```python
import heapq

def dijkstra(adj, start, n):
    # adj[u] = [(v, weight), ...]
    dist = [float('inf')] * n
    dist[start] = 0
    pq = [(0, start)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]:
            continue
        for v, w in adj[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                heapq.heappush(pq, (nd, v))
    return dist
# O((V + E) log V) time
```

### Topological Sort (Kahn's BFS)
```python
from collections import deque

def topo_sort(adj, n):
    indeg = [0] * n
    for u in range(n):
        for v in adj[u]:
            indeg[v] += 1
    q = deque([u for u in range(n) if indeg[u] == 0])
    order = []
    while q:
        u = q.popleft()
        order.append(u)
        for v in adj[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                q.append(v)
    return order if len(order) == n else []  # empty = cycle
# O(V + E) time
```

### Union-Find (Disjoint Set Union)
```python
class DSU:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n
        self.components = n

    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]  # path compression
            x = self.parent[x]
        return x

    def union(self, a, b):
        a, b = self.find(a), self.find(b)
        if a == b:
            return False
        if self.rank[a] < self.rank[b]:
            a, b = b, a
        self.parent[b] = a
        if self.rank[a] == self.rank[b]:
            self.rank[a] += 1
        self.components -= 1
        return True
# O(α(n)) per operation ≈ O(1) amortized
```

### Bellman-Ford (Negative Weights / Cycle Detection)
```python
def bellman_ford(edges, n, start):
    # edges = [(u, v, w), ...]
    dist = [float('inf')] * n
    dist[start] = 0
    for _ in range(n - 1):
        for u, v, w in edges:
            if dist[u] != float('inf') and dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
    # Check negative cycle
    for u, v, w in edges:
        if dist[u] != float('inf') and dist[u] + w < dist[v]:
            return None  # negative cycle
    return dist
# O(V * E) time
```

---

## Dynamic Programming

### 0/1 Knapsack
```python
def knapsack_01(weights, values, capacity):
    n = len(weights)
    dp = [0] * (capacity + 1)
    for i in range(n):
        for w in range(capacity, weights[i] - 1, -1):
            dp[w] = max(dp[w], dp[w - weights[i]] + values[i])
    return dp[capacity]
# O(n * capacity) time, O(capacity) space
```

### Longest Common Subsequence (LCS)
```python
def lcs(a, b):
    m, n = len(a), len(b)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if a[i-1] == b[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1
            else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])
    return dp[m][n]
# O(m * n) time and space
```

### Longest Increasing Subsequence (LIS) — O(n log n)
```python
import bisect

def lis(arr):
    tails = []
    for x in arr:
        pos = bisect.bisect_left(tails, x)
        if pos == len(tails):
            tails.append(x)
        else:
            tails[pos] = x
    return len(tails)
# O(n log n) time, O(n) space
```

### Coin Change (Minimum Coins)
```python
def min_coins(coins, amount):
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    for c in coins:
        for a in range(c, amount + 1):
            dp[a] = min(dp[a], dp[a - c] + 1)
    return dp[amount] if dp[amount] != float('inf') else -1
# O(coins * amount) time
```

### Subset Sum (Boolean)
```python
def subset_sum(nums, target):
    dp = [False] * (target + 1)
    dp[0] = True
    for x in nums:
        for s in range(target, x - 1, -1):
            dp[s] = dp[s] or dp[s - x]
    return dp[target]
# O(n * target) time
```

### Bitmask DP
```python
def bitmask_dp(n, cost):
    # cost[i][j] = cost of assigning job j to person i
    full = (1 << n) - 1
    dp = [float('inf')] * (1 << n)
    dp[0] = 0
    for mask in range(1 << n):
        person = bin(mask).count('1')
        if person >= n:
            continue
        for job in range(n):
            if not (mask & (1 << job)):
                new_mask = mask | (1 << job)
                dp[new_mask] = min(dp[new_mask], dp[mask] + cost[person][job])
    return dp[full]
# O(n * 2^n) time — feasible for n ≤ 20
```

---

## String Algorithms

### KMP (Pattern Matching)
```python
def kmp_search(text, pattern):
    def build_lps(p):
        lps = [0] * len(p)
        length = 0
        i = 1
        while i < len(p):
            if p[i] == p[length]:
                length += 1
                lps[i] = length
                i += 1
            elif length:
                length = lps[length - 1]
            else:
                i += 1
        return lps

    lps = build_lps(pattern)
    matches = []
    i = j = 0
    while i < len(text):
        if text[i] == pattern[j]:
            i += 1
            j += 1
        if j == len(pattern):
            matches.append(i - j)
            j = lps[j - 1]
        elif i < len(text) and text[i] != pattern[j]:
            if j:
                j = lps[j - 1]
            else:
                i += 1
    return matches
# O(n + m) time
```

### Trie
```python
class TrieNode:
    __slots__ = ['children', 'end']
    def __init__(self):
        self.children = {}
        self.end = False

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        node = self.root
        for c in word:
            if c not in node.children:
                node.children[c] = TrieNode()
            node = node.children[c]
        node.end = True

    def search(self, word):
        node = self.root
        for c in word:
            if c not in node.children:
                return False
            node = node.children[c]
        return node.end

    def starts_with(self, prefix):
        node = self.root
        for c in prefix:
            if c not in node.children:
                return False
            node = node.children[c]
        return True
```

### Rolling Hash (Rabin-Karp)
```python
def rabin_karp(text, pattern, base=131, mod=10**18 + 9):
    n, m = len(text), len(pattern)
    if m > n:
        return []

    # Precompute
    power = pow(base, m, mod)
    pat_hash = 0
    for c in pattern:
        pat_hash = (pat_hash * base + ord(c)) % mod

    txt_hash = 0
    matches = []
    for i in range(n):
        txt_hash = (txt_hash * base + ord(text[i])) % mod
        if i >= m:
            txt_hash = (txt_hash - ord(text[i - m]) * power) % mod
        if i >= m - 1 and txt_hash == pat_hash:
            if text[i - m + 1:i + 1] == pattern:  # verify
                matches.append(i - m + 1)
    return matches
# O(n + m) average, O(nm) worst
```

---

## Data Structures

### Segment Tree (Range Query + Point Update)
```python
class SegTree:
    def __init__(self, n):
        self.n = n
        self.tree = [0] * (2 * n)

    def update(self, i, val):
        i += self.n
        self.tree[i] = val
        while i > 1:
            i >>= 1
            self.tree[i] = self.tree[2*i] + self.tree[2*i+1]

    def query(self, l, r):  # [l, r)
        res = 0
        l += self.n
        r += self.n
        while l < r:
            if l & 1:
                res += self.tree[l]
                l += 1
            if r & 1:
                r -= 1
                res += self.tree[r]
            l >>= 1
            r >>= 1
        return res
# O(log n) per operation
```

### Binary Indexed Tree / Fenwick Tree
```python
class BIT:
    def __init__(self, n):
        self.n = n
        self.tree = [0] * (n + 1)

    def update(self, i, delta):
        i += 1
        while i <= self.n:
            self.tree[i] += delta
            i += i & (-i)

    def query(self, i):  # prefix sum [0, i]
        i += 1
        s = 0
        while i > 0:
            s += self.tree[i]
            i -= i & (-i)
        return s

    def range_query(self, l, r):  # [l, r]
        return self.query(r) - (self.query(l - 1) if l > 0 else 0)
# O(log n) per operation
```

### Monotonic Stack
```python
def next_greater(arr):
    """For each element, find index of next greater element."""
    n = len(arr)
    result = [-1] * n
    stack = []  # indices
    for i in range(n):
        while stack and arr[stack[-1]] < arr[i]:
            result[stack.pop()] = i
        stack.append(i)
    return result
# O(n) time
```

### Sparse Table (Immutable Range Min/Max Query)
```python
import math

class SparseTable:
    def __init__(self, arr):
        n = len(arr)
        k = int(math.log2(n)) + 1 if n else 0
        self.table = [[0] * n for _ in range(k)]
        self.table[0] = arr[:]
        self.log = [0] * (n + 1)
        for i in range(2, n + 1):
            self.log[i] = self.log[i // 2] + 1
        for j in range(1, k):
            for i in range(n - (1 << j) + 1):
                self.table[j][i] = min(self.table[j-1][i],
                                        self.table[j-1][i + (1 << (j-1))])

    def query(self, l, r):  # [l, r] inclusive
        j = self.log[r - l + 1]
        return min(self.table[j][l], self.table[j][r - (1 << j) + 1])
# O(n log n) build, O(1) query
```

---

## Math & Number Theory

### Sieve of Eratosthenes
```python
def sieve(n):
    is_prime = [True] * (n + 1)
    is_prime[0] = is_prime[1] = False
    for i in range(2, int(n**0.5) + 1):
        if is_prime[i]:
            for j in range(i*i, n + 1, i):
                is_prime[j] = False
    return [i for i in range(n + 1) if is_prime[i]]
# O(n log log n) time
```

### Modular Exponentiation
```python
def mod_pow(base, exp, mod):
    result = 1
    base %= mod
    while exp > 0:
        if exp & 1:
            result = result * base % mod
        exp >>= 1
        base = base * base % mod
    return result
# O(log exp) time
```

### Modular Inverse
```python
def mod_inv(a, mod):
    return pow(a, mod - 2, mod)  # mod must be prime
# O(log mod) time

# For nCr mod p:
def ncr_mod(n, r, mod):
    if r > n or r < 0:
        return 0
    num = den = 1
    for i in range(r):
        num = num * (n - i) % mod
        den = den * (i + 1) % mod
    return num * pow(den, mod - 2, mod) % mod
```

### GCD / Extended GCD
```python
from math import gcd

def ext_gcd(a, b):
    if b == 0:
        return a, 1, 0
    g, x, y = ext_gcd(b, a % b)
    return g, y, x - (a // b) * y
```

---

## Binary Search Patterns

### Binary Search on Answer
```python
def binary_search_answer(lo, hi, check):
    """Find minimum value where check(mid) is True."""
    while lo < hi:
        mid = (lo + hi) // 2
        if check(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo
# O(log(range) * check_cost) time
```

### Binary Search on Floating Point
```python
def binary_search_float(lo, hi, check, iterations=100):
    for _ in range(iterations):
        mid = (lo + hi) / 2
        if check(mid):
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2
```

---

## Sliding Window / Two Pointers

### Fixed Window
```python
def max_sum_k(arr, k):
    n = len(arr)
    window = sum(arr[:k])
    best = window
    for i in range(k, n):
        window += arr[i] - arr[i - k]
        best = max(best, window)
    return best
# O(n) time
```

### Variable Window (Shrinkable)
```python
def longest_at_most_k_distinct(arr, k):
    from collections import defaultdict
    count = defaultdict(int)
    left = best = 0
    for right in range(len(arr)):
        count[arr[right]] += 1
        while len(count) > k:
            count[arr[left]] -= 1
            if count[arr[left]] == 0:
                del count[arr[left]]
            left += 1
        best = max(best, right - left + 1)
    return best
# O(n) time
```

---

## C++ Templates (for speed-critical problems)

### Fast I/O + Common Setup
```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    cin >> n;
    vector<int> a(n);
    for (int i = 0; i < n; i++) cin >> a[i];

    // solve here

    return 0;
}
```

### Policy-Based Order Statistics Tree (C++)
```cpp
#include <ext/pb_ds/assoc_container.hpp>
#include <ext/pb_ds/tree_policy.hpp>
using namespace __gnu_pbds;

typedef tree<int, null_type, less<int>, rb_tree_tag,
             tree_order_statistics_node_update> ordered_set;

// os.find_by_order(k) → iterator to k-th element (0-indexed)
// os.order_of_key(v) → count of elements strictly less than v
```

---

## Complexity Cheat Sheet

| N limit | Target complexity | Typical approach |
|---------|------------------|-----------------|
| ≤ 10 | O(N!) | Brute force / permutations |
| ≤ 20 | O(2^N) | Bitmask DP |
| ≤ 500 | O(N³) | Floyd-Warshall, 3D DP |
| ≤ 5,000 | O(N²) | Standard DP, 2D loops |
| ≤ 10^5 | O(N log N) | Sorting, segment tree, binary search |
| ≤ 10^6 | O(N) | Linear scan, two pointers, hash |
| ≤ 10^9 | O(√N) or O(log N) | Math, binary search on answer |
| ≤ 10^18 | O(log N) | Matrix exponentiation, math |
