"""
Problem Link : https://practice.geeksforgeeks.org/problems/minimum-spanning-tree/1
Platform     : GFG
Difficulty   : Medium
"""

class Solution:
    def primMST(self, adj: list[list[list[int]]]) -> int:
        # code here
        edges = []
        n = len(adj)
        cost = 0
        merge_count = 0
        parent = [i for i in range(n)]
        size = [1] * n

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])

            return parent[x]

        def union(x, y):
            root_x = find(x)
            root_y = find(y)

            if root_x == root_y:
                return False

            if size[root_x] < size[root_y]:
                root_x, root_y = root_y, root_x

            parent[root_y] = root_x
            size[root_x] += size[root_y]

            return True

        for u in range(n):
            for v, w in adj[u]:
                edges.append((w,u,v))

        edges.sort()

        for dist, u, v in edges:
            if union(u, v):
                cost += dist
                merge_count += 1

        return cost
        
        
'''
Approach - kruskal
tc :O(V+E)+ O(ElogE) + O(E.ɑ(V)) ~ O(V+ElogE)
sc: O(V+E)

'''

