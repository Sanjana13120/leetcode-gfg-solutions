"""
Problem Link : https://leetcode.com/problems/network-delay-time/
Platform     : LeetCode
Difficulty   : Medium
"""

class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        heap = [(0, k)]
        visited = [False] * (n + 1)
        count = 0
        ans = 0

        adj = [[] for _ in range(n+1)]

        for u, v, w in times:
            adj[u].append((v, w))

        while heap:
            curr_time, node = heapq.heappop(heap)

            if visited[node]:
                continue

            visited[node] = True
            count += 1
            ans = max(ans, curr_time)

            for neighbor, edge_time in adj[node]:
                new_time = curr_time + edge_time
                heapq.heappush(heap, (new_time, neighbor))

        return ans if count == n else -1


"""
tc: O(ElogE) + O(V+E) + O(V) ~ O((V+E)logV)
sc: O(V+E) +O(V) + O(E) ~ O(V+E)

goal - Return the minimum time it takes for all the n nodes to receive the signal. If it is impossible for all the n nodes to receive the signal, return -1.

Input: times = [[2,1,1],[2,3,1],[3,4,1]], n = 4, k = 2

Approach - Dijikstra

build min heap
build adj list
visited = [F F F F F]
count = 0
ans = 0
until heap not empty:
    pop smallest node - currtime, node
    if already visited skip 
    else mark as visited, inc count, find ans
    check itd adj and find newtime = curtime + edgetime
    append its neighbors to heap

return ans if count==n else -1

    

adj=[[], [], [(1,1), (3,1)], (4,1),[]]
count=0
ans=0
heap = [(0,2)] (time, node)

curr_time = 0, node = 2 heap = []
visited = [F F T F F]
count=1 ans=max(0,0)=0
check its adj (1,1), (3,1)
    process (1,1) -> newtime = 0+1=1 heap=[(1,1)]
    process (3,1) -> newtime = 0+1=1 heap=[(1,1), (1,3)]

curr_time = 1, node = 1 heap = [(1,3)]
visited = [F T T F F]
count=2 ans=max(0,1)=1
check its adj of 1 is []

curr_time = 1, node = 3 heap = []
visited = [F T T T F]
count=3 ans=max(1,1)=1
check its adj of 3 is (4,1)
    process (4,1) -> newtime = 1+1=2 heap= [(2,4)]

curr_time = 2, node = 4 heap = []
visited = [F T T T T]
count=4 ans=max(1,2)=2
check its adj of 4 is []

return ans=2 coz 4==4

--------------------------------------------------------------------------------------------------------------
Input: times = [[1,2,1]], n = 2, k = 1

heap = [(0,1)]
count=0 ans=0
adj = [[], (2,1),[]]
visited = [F F F F F]

currtime = 0 node=1 heap=[]
count=1 ans=0
visited = [F T F]
check its adj of 1 is (2,1)
    process (2,1) --> newtime = 0+1=1 heap=[(1,2)]

currtime = 1 node= 2 heap=[]
count=2 ans=max(0,1)=1
visited = [F T T]
check its adj of 2 is []

return ans=1 coz 2==2

--------------------------------------------------------------------------------------------------------------
Input: times = [[1,2,1]], n = 2, k = 2

heap = [(0,2)]
count=0 ans=0
adj = [[], (2,1),[]]
visited = [F F F]

currtime = 0 node=2 heap=[]
count=1 ans=0
visited = [F F T]
check its adj of 2 is []

heap is empty 
so return -1 since 1!=2

"""

