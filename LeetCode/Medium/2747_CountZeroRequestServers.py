"""
Problem Link : https://leetcode.com/problems/count-zero-request-servers/
Platform     : LeetCode
Difficulty   : Medium
"""

import bisect
from collections import defaultdict


class Solution:
    def countServers(self, n, logs, x, queries):
        logs.sort(key=lambda log: log[1])

        sorted_queries = sorted((q, i) for i, q in enumerate(queries))

        ans = [0] * len(queries)
        freq = defaultdict(int)

        left = right = active = 0
        L = len(logs)

        for q, idx in sorted_queries:
            start = q - x
            end = q

            # Add logs entering the window
            while right < L and logs[right][1] <= end:
                server = logs[right][0]

                if freq[server] == 0:
                    active += 1

                freq[server] += 1
                right += 1

            # Remove logs leaving the window
            while left < right and logs[left][1] < start:
                server = logs[left][0]

                freq[server] -= 1

                if freq[server] == 0:
                    active -= 1

                left += 1

            ans[idx] = n - active

        return ans


# class Solution:
#     def countServers(
#         self, n: int, logs: List[List[int]], x: int, queries: List[int]
#     ) -> List[int]:
#         freq = defaultdict(list)
#         arr = []

#         for server, time in logs:
#             freq[server].append(time)

#         for times in freq.values():
#             times.sort()

#         for q in queries:
#             start = q - x
#             end = q
#             active = 0

#             for server, times in freq.items():
#                 left = bisect.bisect_left(times, start)
#                 right = bisect.bisect_right(times, end)

#                 if left < right:
#                     active += 1

#             arr.append(n - active)

#         return arr


"""
tc: O(LlogL+QNlogL)
​sc: O(L+Q)

​L = number of logs
N = number of servers
Q = number of queries

goal- Return a 0-indexed integer array arr of length queries.length where arr[i] represents the number of servers that did not receive any requests during the time interval [queries[i] - x, queries[i]].

Approach:
1. build hashmap
2. traverse each query 


-----------------------------------------------------------------------------------------------
Input: n = 3, logs = [[1,3],[2,6],[1,5]], x = 5, queries = [10,11]
server 1: 3 and 5
server 2: 6
server 3: NA

[1,2]

freq = {1:[3,5], 2:[6]}
isActive = [F F F]
arr=[]

query 1
    query = 10
    start = 10 - 5 = 5
    end = 10
    Time window: [5,10]
    isActive= [T T F]
    active= 2
    inactive=3-2=1


query 2
    query = 11
    start = 11 - 5 = 6
    end = 10
    Time window: [6,11]
    isActive= [F T F]
    active= 1
    inactive=3-1=2

return [1,2]

"""

