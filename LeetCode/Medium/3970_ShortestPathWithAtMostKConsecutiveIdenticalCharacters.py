"""
Problem Link : https://leetcode.com/problems/shortest-path-with-at-most-k-consecutive-identical-characters/
Platform     : LeetCode
Difficulty   : Medium
"""

class Solution:
    def shortestPath(self, n: int, edges: List[List[int]], labels: str, k: int) -> int:
        adj = [[] for _ in range(n)]

        for u, v, w in edges:
            adj[u].append((v, w))

        heap = [(0, 0, 1)]
        dist = {(0, 1): 0}

        while heap:
            d, node, count = heapq.heappop(heap)

            if d != dist.get((node, count), float("inf")):
                continue

            if node == n - 1:
                return d

            for v, w in adj[node]:
                new_count = count + 1 if labels[node] == labels[v] else 1

                if new_count > k:
                    continue

                new_dist = d + w

                if new_dist < dist.get((v, new_count), float("inf")):
                    dist[v, new_count] = new_dist
                    heapq.heappush(heap, (new_dist, v, new_count))

        return -1


"""
tc: O((VK+EK)log(VK))
sc: O(VK+EK)

goal - Return the minimum total edge weight of a path from node 0 to node n - 1 such that the concatenation of the labels of the nodes along the path contains at most k consecutive identical characters. If no valid path exists, return -1.

Approach: Dijkstra + State Expansion
- Build adjacency list.
- Use min heap: (distance, node, consecutive_count).
- Maintain dist[(node, count)] because reaching the same node with different counts represents different states.
- If current and neighbor labels are same, increment count; otherwise reset to 1.
- Skip if count > k.
- Return distance when destination is popped from heap.

Input: n = 3, edges = [[0,1,1],[1,2,1],[0,2,3]], labels = "aab", k = 1

adj = [0:[(1,1), (2,3)],  1:[(2,1)], 2 → []]

heap = [(0,0,1)]
dist = {(0,1):0}

d, node, count = 0,0,1
adj of 0 is 1 and 2
    process 1
        curr char=a
        neigh char =a
        new count=1+1=2>k? so not possible
    
    process 2
        curr char = a
        nei char= b
        new count=1>k? no so new dist =1+2=3

        heap = [(3, 2, 1)]
        dist = {(0, 1): 0, (2, 1): 3 }


pop heap
d,node,count=3,2,1
adj of 2 is [] and we reached n-1 so return dist=3



"""

