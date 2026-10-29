"""
Problem Link : https://leetcode.com/problems/rotate-image/
Platform     : LeetCode
Difficulty   : Medium
"""

class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """

        r = len(matrix)
        c = len(matrix[0])

        for i in range(r):
            for j in range(i + 1, c):
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

        for row in matrix:
            row.reverse()


'''
tc: O(n**2)
Transpose: O(n**2)
Reverse each row:  O(n**2)
Combined:  O(n**2) + O(n**2) = O(n**2)

sc: O(1)

goal - rotate it by 90 degrees clockwise.

Approach:
1. transpose the matrix
2. reverse each row

'''
