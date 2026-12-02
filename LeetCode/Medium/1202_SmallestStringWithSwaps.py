"""
Problem Link : https://leetcode.com/problems/smallest-string-with-swaps/
Platform     : LeetCode
Difficulty   : Medium
"""

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        parent = list(range(n))
        size = [0] * n

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])

            return parent[x]

        def union(x, y):
            root_x = find(x)
            root_y = find(y)

            if root_x == root_y:
                return

            if size[root_x] < size[root_y]:
                root_x, root_y = root_y, root_x

            parent[root_y] = root_x

            if size[root_x] == size[root_y]:
                size[root_x] += 1

        for a, b in pairs:
            union(a, b)

        components = defaultdict(list)

        for i in range(n):
            components[find(i)].append(i)

        res = list(s)
        for values in components.values():
            ch = sorted(s[i] for i in values)
            for idx, ch in zip(values, ch):
                res[idx] = ch

        return "".join(res)


"""
tc: O(E.α(V) + VlogV)
sc: O(V)
goal - Return the lexicographically smallest string that s can be changed to after using the swaps

Approach: Disjoint Set Union (DSU) + Sorting
- Treat string indices as graph nodes and swap pairs as undirected edges.
- Any characters within the same connected component can be freely rearranged into any order.
- Step 1: Use Union-Find (with path compression and union by rank) to group all connected indices.
- Step 2: Map each root parent to a sorted list of its component's indices.
- Step 3: For each component, extract its characters, sort them alphabetically, and place them back into their sorted indices.

Input: s = "dcab", pairs = [[0,3],[1,2]]

parent = [0 1 2 3]
Step 1: Find parent
find(0) - 0 and find(3) - 3
so union parent = [3 1 2 3]

find(1) - 1 and find(2) - 2
so union parent = [3 2 2 3]

Step 2: Build the component
loop 0 to 4 and find the component(find(i)).append(i)
i=0 0-3
i=1 1-2
i=2 2
i=3 3

component = {3:[0,3] 2:[1,2]}

step 3: sort 
res= [d,c,a,b]
[0,3] -- are d,b sort them b,d 
res= [b,c,a,d]

[1,2] -- are c,a sort them a,c
res = [b,a,c,d]

res = bcad


"""

