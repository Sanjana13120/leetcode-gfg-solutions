"""
Problem Link : https://leetcode.com/problems/number-of-closed-islands/
Platform     : LeetCode
Difficulty   : Medium
"""

class Solution:
    def closedIsland(self, grid: list[list[int]]) -> int:

        count = 0
        rows = len(grid)
        cols = len(grid[0])

        def dfs(i, j):
            if i < 0 or j < 0 or i >= rows or j >= cols:
                return False

            if grid[i][j] == 1:
                return True

            grid[i][j] = 1

            up = dfs(i - 1, j)
            down = dfs(i + 1, j)
            left = dfs(i, j - 1)
            right = dfs(i, j + 1)

            return up and down and left and right

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 0 and dfs(i, j):
                    count += 1

        return count


"""
tc: O(rows*cols)
sc: O(rows*cols)

goal - Return the number of closed islands.

closed islands - left right up down surrounded by 1's

Observation

1. Find connected components of 0s using DFS.
2. If any cell in a component reaches outside the grid, that island is not closed.
3. Count the component only if it does not touch the boundary.

Approach: DFS

1. Iterate through every cell.
2. If grid[i][j] == 0, run DFS.
3. In DFS:
        Out of bounds → return False.
        Cell is 1 → return True.
        Otherwise, mark the cell as 1 (visited).
        Explore up, down, left, and right.
        Return the AND of all four results.
4. If DFS returns True, increment count.
5. Return count.

Input: grid = [[0,0,1,0,0],[0,1,0,1,0],[0,1,1,1,0]]

   0 1 2 3 4
0  0 0 1 0 0 
1  0 1 0 1 0
2  0 1 1 1 0

rows=3 cols=5


i=1 j=2
0==0? yes
    dfs(1,2)
        mark as 1 
        top - 1 
        bottom - 1
        left - 1
        right -1 

    so top and bottom and left and right == T return T
count=1


   0 1 2 3 4
0  0 0 1 0 0 
1  0 1 1 1 0
2  0 1 1 1 0

return count





"""

