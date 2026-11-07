"""
Problem Link : https://leetcode.com/problems/process-tasks-using-servers/
Platform     : LeetCode
Difficulty   : Medium
"""

import heapq

class Solution:
    def assignTasks(self, servers: list[int], tasks: list[int]) -> list[int]:
        available = [(weight, idx) for idx, weight in enumerate(servers)]
        heapq.heapify(available)

        busy = []
        ans = []
        time = 0

        for i, task in enumerate(tasks):

            time = max(time, i)

            while busy and busy[0][0] <= time:
                finish_time, weight, idx = heapq.heappop(busy)
                heapq.heappush(available, (weight, idx))

            if not available:
                time = busy[0][0]

                while busy and busy[0][0] <= time:
                    finish_time, weight, idx = heapq.heappop(busy)
                    heapq.heappush(available, (weight, idx))

            weight, idx = heapq.heappop(available)
            ans.append(idx)

            heapq.heappush(busy, (task + time, weight, idx))

        return ans


"""
tc: O(n) + O(logn) + O(m log n) = O(n + mlogn)
sc: O(m+n)

n = no of servers
m = no of tasks

goal - Build an array ans​​​​ of length m, where ans[j] is the index of the server the j​​​​​​th task will be assigned to. Return the array ans​​​​

Approach: Two Min-Heaps

1. Maintain 2 heaps:
    - available: (weight, index) → smallest weight, then smallest index.
    - busy: (finish_time, weight, index) → earliest finishing server.
2. Initially, put all servers into available.
3. Iterate through tasks:
    - Update time: time = max(time, i).
4. If available is empty:
    - Jump to busy[0][0] (earliest finish time).
    - Move all servers finishing at that time to available.
5. Pop the highest-priority server from available.
    - Append its index to ans.
    - Push (time + task, weight, index) into busy.
6. Return ans.


-----------------------------------------------------------------------------------------------------------
Input: servers = [3,3,2], tasks = [1,2,3,2,1,2]
available = [] busy= [] ans=[]

available  =[(2,2), (3,0), (3,1)]
At time 0:  
    not available 
    Finish time = 1 Weight,Index = 2,2  available  =[(3,0), (3,1)]
    busy = [(1,2,2)]  
    ans= [2]

at time 1:
    time=2 
    busy[0][0]=1 <=1? yes
        pop busy finsih=1, w=2, idx=2 busy = [(3, 2, 2)]
        ans= [2,2]
        available  =[(3,0), (3,1)]

at time 2:
    time=3
    busy[0][0]=3<=2? no 
    Available heap has servers 0 and 1. Both have weight 3, so choose smaller index: server 0.
    ans= [2,2,0]
    busy = [(3, 2, 2), (5,3,0)]
    available  =[(3,1)]

at time 3:
    time=2
    busy[0][0]=3<=3? yes so assign server 2 ans=[2,2,0,2]
    available  =[(3,1)]
    busy = [(5, 2, 2), (5, 3, 0)]

at time 4:
    time=1
    5<=4? no 5<=4? no
    server 1 is free ans= [2,2,0,2,1]
    available= []
    busy = [(5, 2, 2), (5,3,1) (5, 3, 0)]

at time 5:
    time=2
    available =[(2,2), (3,0), (3,1)]
    busy=[]
    5<=5 so assign to server 2 ans=[2,2,0,2,1,2]


-----------------------------------------------------------------------------------------------------------





"""

