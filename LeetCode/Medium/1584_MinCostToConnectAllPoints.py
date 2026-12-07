"""
Problem Link : https://leetcode.com/problems/min-cost-to-connect-all-points/
Platform     : LeetCode
Difficulty   : Medium
"""

class Solution:
    def minCostConnectPoints(self, points: list[list[int]]) -> int:
        n = len(points)
        edges = []
        parent = [i for i in range(n)]
        merge_count = 0
        cost = 0
        size = [1] * n

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])

            return parent[x]

        def union(u, v):
            root_x = find(u)
            root_y = find(v)

            if root_x == root_y:
                return False

            if size[root_x] < size[root_y]:
                root_x, root_y = root_y, root_x

            parent[root_y] = root_x
            size[root_x] += root_y

            return True

        for i in range(n):
            x1, y1 = points[i]
            for j in range(i + 1, n):
                x2, y2 = points[j]
                dist = abs(x1 - x2) + abs(y1 - y2)
                edges.append((dist, i, j))

        edges.sort()

        for dist, u, v in edges:
            if union(u, v):
                merge_count += 1
                cost += dist

            if merge_count == n - 1:
                break

        return cost


"""
sc: 

goal - Return the minimum cost to make all points connected. All points are connected if there is exactly one simple path between any two points.

Approach: Kruskal 
since connect all vertices, no cycle
tc: O(n²) + O(n²logn) + O(n² . α(n)) ~ O(n²logn)
sc: O(n²)

build adj list with manhattan dist
sort edges
perform dsu
and 

Input: points = [[0,0],[2,2],[3,10],[5,2],[7,0]]

AB = (4,0,1)
AC = (13,0,2)
AD = (7,0,3)
AE = (7,0,4)
BC = (9,1,2)
BD = (3,1,3)
BE = (7,1,4)
CD = (10,2,3)
CE = (14,2,4)
DE = (4,3,4)

edges = [(3,1,3),(4,0,1),(4,3,4)....]

parent = [0 1 2 3 4]
cost = 0
merge = 0

process (3,1,3)
1 and 3 are not connected parent = [0 1 2 1 4]
merge=1 cost=3

process (4,0,1)
0 and 1 are not connected  parent = [0 0 2 1 4]
merge=2 cost=7

process (4,3,4)
3 and 4 are not connected parent = [0 0 2 1 0]
merge = 3 cost=11

process (7,0,3)
0 and 3 are connected skip

process (7,0,4)
0 and 4 are connected skip

process (7,1,4)
1 and 4 are connected skip

process (9,1,2)
1 and 2 are not connected  parent = [0 0 0 1 0]
merge=4 cost=20

merge ==n-1?4==4?yes
so stop
"""

