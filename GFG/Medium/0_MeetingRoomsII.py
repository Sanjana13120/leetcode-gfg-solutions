"""
Problem Link : https://practice.geeksforgeeks.org/problems/attend-all-meetings-ii/1
Platform     : GFG
Difficulty   : Medium
"""

import heapq

class Solution:
    def minMeetingRooms(self, start, end):
        # code here

        meetings = sorted(zip(start, end))
        heap = []
        rooms = 0

        for s, e in meetings:
            while heap and heap[0] <= s:
                heapq.heappop(heap)

            heapq.heappush(heap, e)
            rooms = max(rooms, len(heap))

        return rooms

'''
tc: O(nlogn)
sc: O(n)

goal - return the minimum number of rooms required to attend all meetings.

Approach: grredy + heap

1. combine start and end time and sort by start time
2.

Input: start[] = [1, 10, 7], end[] = [4, 15, 10]

[1, 4], [7, 10] and [10, 15]

heap = []

process (1, 4)
heap = [4]

process (7, 10)
4 <= 7? yes so pop 4 heap = []
heap = [10]

process (10, 15)
10 <= 10? yes so pop 10 heap = []
heap = [15]

return len(heap) = 1

Input: start[] = [2, 9, 6], end[] = [4, 12, 10]

[2, 4] [6, 10] [9, 12]

heap = []

process (2, 4)
heap = [4]

process (6, 10)
4 <= 6? yes heap = []
heap = [10]

process (9, 12)
10 <= 9? no
heap = [10, 12]

len(heap) = 2
'''

