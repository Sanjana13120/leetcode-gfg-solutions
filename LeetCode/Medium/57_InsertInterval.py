"""
Problem Link : https://leetcode.com/problems/insert-interval/
Platform     : LeetCode
Difficulty   : Medium
"""

class Solution:
    def insert(
        self, intervals: list[list[int]], newInterval: list[int]
    ) -> list[list[int]]:

        res = []

        for i in range(len(intervals)):

            if intervals[i][1] < newInterval[0]:
                res.append(intervals[i])

            elif intervals[i][0] > newInterval[1]:
                res.append(newInterval)
                res.extend(intervals[i:])
                return res

            else:
                newInterval = [
                    min(newInterval[0], intervals[i][0]),
                    max(newInterval[1], intervals[i][1]),
                ]

        res.append(newInterval)

        return res


"""
tc: O(n)
sc: O(n)


goal - Return intervals after adding newInterval.

intervals = [start, end] ....

we have to insert newinterval in intervals 
    if overlap - take min and max
    if not simply insert 

it should be in sorted order only

approach:
1. If the current interval ends before the new interval starts, append it unchanged.
2. If the current interval starts after the new interval ends, append newInterval and the remaining intervals, then return.
3. Otherwise, merge the overlapping intervals by updating the minimum start and maximum end.
4. After the loop, append newInterval because it may not have been inserted yet.
5. Return res.

------------------------------------------------------------------------------------------------------------------------------------

1. compare the end of intervals with start of newinterval
    if intervals[i][1] < newInterval[0] 
        then append intervals[i] to res

2. compare start of intervals with end of newInterval
    if intervals[i][0] > newInterval[1]
        then append newInterval
        and extend the reianing intervals

3. otherwise they ovelap so find min(newInterval[0], intervals[i][0]) and max(newInterval[1],  intervals[i][1])

------------------------------------------------------------------------------------------------------------------------------------

Input: intervals = [[1,3],[6,9]], newInterval = [2,5]

compare [1,3] and [2,5]
3<2? no
1>5? no

min(1,2)=1 and max(3,5)=5 --> [1,5]

compare [6,9] with [1,5]
9<1?no
6>5? yes 
    res= [[1,5], [6,9]]

------------------------------------------------------------------------------------------------------------------------------------

Input: intervals = [[1,2],[3,5],[6,7],[8,10],[12,16]], newInterval = [4,8]

compare [1,2] and [4,8]
2<4? yes res=[[1,2]]

compare [3,5] and [4,8]
5<4? no
3>8? no

min(3,4)=3 and max(5,8)=8 --> newInterval= [3,8]

compare [6,7] and [3,8]
7<3? no
6>8? no
min(6,3)=3 and max(7,8)=8 --> newInterval= [3,8]

compare [8,10] and [3,8]
10<3? no
8>8? no
min(8,3)=3 and max(10,8)=10 --> newInterval= [3,10]

compare [12,16] and [3,10]
16<3? no
12>10? yes
    append newInterval --> res=[[1,2], [3,10]]
    extend res --> res=[[1,2], [3,10], [12,16]]

"""

