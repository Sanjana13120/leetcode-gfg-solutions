"""
Problem Link : https://practice.geeksforgeeks.org/problems/minimum-cost-to-connect-all-houses-in-a-city/1
Platform     : GFG
Difficulty   : Medium
"""

class Solution:
    def minCost(self, houses: list[list[int]]) -> int:
        # code here
        edges = []
        n = len(houses)
        merge_count = 0
        cost = 0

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

        for i in range(n):
            x1, y1 = houses[i]
            for j in range(i + 1, n):
                x2, y2 = houses[j]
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
tc: O(n²) + O(n²logn) + O(n² .ɑ(n)) ~ O(n²logn)
sc: O(n²)

goal - find the minimum cost to connect all the houses of the city.

approach: Kruskal

Input: n = 5 houses[][] = [[0, 7], [0, 9], [20, 7], [30, 7], [40, 70]]

AB - (2,0,1)
AC - (20,0,2)
AD - (30,0,3)
AE - (103,0,4)
BC - (22,1,2)
BD - (32,1,3)
BE - (101,1,4)
CD - (10,2,3)
CE - (83,2,4)
DE - (73,3,4)

Merge=0
cost=0
parent = [0,1,2,3,4]

process (2,0,1)
0 and 1 are not connected parent = [0,0,2,3,4]
merge=1 cost=2

process (10,2,3)
2 and 3 are not connected parent = [0,0,2,2,4]
merge=2 cost=12

process (20,0,2)
0 and 2 are not connected parent = [0,0,0,2,4]
merge=3 cost=32

process (22,1,2)
1 and 2 are connected skip

process (30,0,3)
0 and 3 are connected skip

process (32,1,3)
1 and 3 are connected skip

process (73,3,4)
3 and 4 are not connected parent = [0,0,0,2,0]
merge=4 cost=32+73=105

merge=4==5-1 so stop
return 105






"""

