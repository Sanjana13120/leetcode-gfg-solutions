"""
Problem Link : https://leetcode.com/problems/transpose-matrix/
Platform     : LeetCode
Difficulty   : Easy
"""

class Solution:
    def transpose(self, matrix: list[list[int]]) -> list[list[int]]:
        r = len(matrix)
        c = len(matrix[0])

        rotated = [[0] * r for _ in range(c)]

        for i in range(r):
            for j in range(c):
                rotated[j][i] = matrix[i][j]

        return rotated


'''
tc: O(r*c)
sc: O(r*c)


matrix = [[1,2,3],[4,5,6]]

  0 1 2
0 1 2 3
1 4 5 6

  0 1
0 1 4
1 2 5
2 3 6


'''
