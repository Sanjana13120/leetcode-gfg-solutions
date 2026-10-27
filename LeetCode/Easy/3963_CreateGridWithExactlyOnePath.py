"""
Problem Link : https://leetcode.com/problems/create-grid-with-exactly-one-path/
Platform     : LeetCode
Difficulty   : Easy
"""

class Solution:
    def createGrid(self, m: int, n: int) -> list[str]:

        grid = [["#" for i in range(n)] for j in range(m)]

        for j in range(n):
            grid[0][j] = "."

        for i in range(m):
            grid[i][n - 1] = "."

        return ["".join(row) for row in grid]


"""
tc: O(n*m)
sc: O(n*m)

goal - Return any grid such that there is exactly one valid path from the top-left cell to the bottom-right cell.

valid path - sequence of free cells -> (.)
    - start at (0,0)
    - ends at  (m-1,n-1)
    - moves right or down only

. -> free cell
# -> obstacle

Approach: Construct One Path

1. Initialize the entire grid with #.
2. Make every cell in the first row ..
3. Make every cell in the last column ..
4. Convert each row into a string and return the list of strings.


Input: m = 2, n = 3

# # #
# # #


. . .
# # #

. . . 
# # .






"""

