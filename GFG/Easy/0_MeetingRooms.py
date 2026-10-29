"""
Problem Link : https://practice.geeksforgeeks.org/problems/attend-all-meetings/1
Platform     : GFG
Difficulty   : Easy
"""

class Solution:
    def canAttend(self, arr: list[list[int]]) -> bool:
        # code here

        arr.sort(key = lambda x: x[0])

        for i in range(len(arr) - 1):
            if arr[i][1]>arr[i + 1][0]:
                return False

        return True

'''
tc: O(nlogn)
sc: O(n)

goal - check if it is possible for a person to attend all the meetings such that he can attend only one meeting at a particular time.
Approach: Sorting + Linear Scan

The meetings must not overlap.

If any two meetings overlap → return False.
If no meetings overlap → return True.

1. Sort all intervals by their start time.
2. Compare consecutive meetings:
    Check whether the previous meeting's end time is greater than the next meeting's start time.
    If prev.end > next.start, return False.
3. If no overlapping meetings are found, return True.

----------------------------------------------------------------------------------------------------------------------------------------
Input: arr[][] = [[1, 4], [10, 15], [7, 10]]

[1, 4], [7, 10], [10, 15]

compare (1,4) and (7,10)
4>7? no

(7,10) and (10,15)
10>10? no

return True


----------------------------------------------------------------------------------------------------------------------------------------
Input: arr[][] = [[2, 4], [9, 12], [6, 10]]

[2, 4] [6, 10] [9, 12]

'''

