"""
Problem Link : https://leetcode.com/problems/minimum-xor-path-in-a-grid/
Platform     : LeetCode
Difficulty   : Medium
"""

class Solution:
    def minCost(self, grid: list[list[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])

        dp = [[set() for _ in range(cols)] for _ in range(rows)]

        dp[0][0].add(grid[0][0])

        for i in range(rows):
            for j in range(cols):
                if i==0 and j==0:
                    continue

                if i>0:
                    for x in dp[i-1][j]:
                        dp[i][j].add(x^grid[i][j])

                if j>0:
                    for x in dp[i][j-1]:
                        dp[i][j].add(x^grid[i][j])

        return min(dp[rows-1][cols-1])

                
"""
tc: O(m*n*k)
sc: O(m*n*k)

k = maximum number of distinct XOR values stored in any cell

goal - Return the minimum possible XOR value among all valid paths from (0, 0) to (m - 1, n - 1).

(0,0) and reach (m-1, n-1)


Approach: DP

base: dp[0][0] = {grid[0][0]}

state: dp[i][j] = set of all possible XOR value for path reaching (i,j)
We use a set because multiple paths may produce the same XOR value, and we only need distinct values.

transition: For each cell (i, j), we can reach it from the top or the left.

From the top: For every XOR value x in dp[i - 1][j], add x ^ grid[i][j] to dp[i][j].
From the left: For every XOR value x in dp[i][j - 1], add x ^ grid[i][j] to dp[i][j].
We skip any neighbor that is outside the grid.

return min(dp[m - 1][n - 1])

------------------------------------------------------------------------------------------------------------------

Input: grid = [[1,2],[3,4]]

  0 1
0 1 2
1 3 4

dp = [{1} {} 
      {} {} ]

process (0,1)
we can reach (0,1) from left only so 1^2=3
dp[0][1]=3

process (1,0)
we can reach (1,0) from top only so 1^3=2
dp[1][0]=2

process (1,1)
we can reach 1,1 from top and left
so 3^4=7, 2^4=6
dp[1,1] = {7,6}


dp = [{1} {3} 
      {2} {7,6}]

      min(7,6)=6


------------------------------------------------------------------------------------------------------------------

Input: grid = [[6,7],[5,8]]

dp = [ {6} {}
       {} {}
    ]

process (0,1)
we can reach from left  - 6^7=1

process (1,0)
we can reach from top - 6^5 = 3

process (1,1)
we can reach from top and left
1^8= 9 3^8=11

dp = [ {6} {1}
       {3} {9,11}
    ]

min(9,11)=9


"""

