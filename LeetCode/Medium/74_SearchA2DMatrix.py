"""
Problem Link : https://leetcode.com/problems/search-a-2d-matrix/
Platform     : LeetCode
Difficulty   : Medium
"""

class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        row = len(matrix)
        col = len(matrix[0])
        start = 0
        end = (row * col) - 1
        
        while start <= end:
            mid = start + (end - start) // 2
            r = mid // col
            c = mid % col

            if matrix[r][c] == target:
                return True

            elif matrix[r][c] < target:
                start = mid + 1

            else:
                end = mid - 1
            
        return False

'''
tc: O(log(row*col))
sc: O(1)

goal - Given an integer target, return true if target is in matrix or false otherwise.

condition 
    1. each row is sorted
    2. first int of each row is greater than last int of prev row

Approach: Binary search
    - coz sorted 

we can flatten the 2d row to 1D row
row = 3
cols = 4

matrix = [[1,3,5,7],[10,11,16,20],[23,30,34,60]], target = 3

0 1 2 3  4  5  6  7 8  9  10 11
1 3 5 7 10 11 16 20 23 30 34 60

start = 0 end = 11 mid = 5
11>3 end=mid-1 = 4

start = 0 end = 4 mid = 2
5>3 end = mid-1= 1

start =0  end=1 mid=0
1<3 start=mid+1=1

start=1 end=1 mid=1
3==3? return True

---------------------------------------------------------------------------------------------------

Input: matrix = [[1,3,5,7],[10,11,16,20],[23,30,34,60]], target = 13

0 1 2 3  4  5  6  7 8  9  10 11
1 3 5 7 10 11 16 20 23 30 34 60

start = 0 end = 11 mid = 5
11<13 start=mid+1=5

start = 6 end = 11 mid = 8
23>13 end = 7

start = 6 end = 7 mid = 6
16>13 end=5

start=6 end=5 6<=5? no

return False



'''
