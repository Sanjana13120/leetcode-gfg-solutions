"""
Problem Link : https://practice.geeksforgeeks.org/problems/peak-element/1
Platform     : GFG
Difficulty   : Medium
"""

class Solution:
    def peakElement(self, arr):
        # Code here
        start = 0
        end = len(arr) - 1

        while start < end:
            mid = start + (end - start) // 2
            if arr[mid] < arr[mid + 1]:
                start = mid + 1
            else:
                end = mid

        return start


"""
tc: O(logn)
sc: O(1)

Approach: Binary Search

Input: arr = [1, 2, 4, 5, 7, 8, 3]

0 1 2 3 4 5 6
1 2 4 5 7 8 3
        s e
        m

start= 0 end = 6
mid = 3
5<7? start = 4

start = 4 end= 6
mid = 5
8>3 end=5

start=4 end=5
mid=4
7<8 start=5

start=5 end=5
5<5 F

return 5

"""

