"""
Problem Link : https://leetcode.com/problems/count-servers-that-communicate/
Platform     : LeetCode
Difficulty   : Medium
"""

class Solution:
    def countServers(self, grid: list[list[int]]) -> int:
        r = len(grid)
        c = len(grid[0])
        count = 0

        rows = [0] * r
        cols = [0] * c

        for i in range(r):
            for j in range(c):
                if grid[i][j] == 1:
                    rows[i] += 1
                    cols[j] += 1

        for i in range(r):
            for j in range(c):
                if grid[i][j] == 1 and (rows[i] > 1 or cols[j] > 1):
                    count += 1

        return count


"""
tc: O(r*c)
sc: O(r+c)


goal - Return the number of servers that communicate with any other server.
Two servers are said to communicate if they are on the same row or on the same column.

1 - server 
0 - no server

Approach: Two-pass (Row and Column Frequency Counting)

1. Initialize two arrays:
   - rows: stores the number of servers in each row.
   - cols: stores the number of servers in each column.
2. First pass:
   - Traverse the entire grid.
   - If grid[i][j] == 1, increment rows[i] and cols[j].
3. Second pass:
   - Traverse the grid again.
   - If grid[i][j] == 1 and (rows[i] > 1 or cols[j] > 1),
     increment count.
4. Return count.


Input: grid = [[1,0],[1,1]]

  0 1
0 1 0
1 1 1

count=0
rows = [0 0]
cols = [0 0]

grid[0][0]==1? yes
    rows = [1 0]
    cols = [1 0]

grid[0][1]==1?no

grid[1][0]==1? yes
    rows = [1 1]
    cols = [1 0]

grid[1][1]==1? yes
    rows = [1 2]
    cols = [2 1]


grid[0][0]==1? and rows[0]>1 or cols[0]>1? yes count=1
grid[0][1]==1? no
grid[1][0]==1? yes and rows[1]>1 or cols[0]>1? yes count=2
grid[1][1]==1? yes and rows[1]>1 or cols[1]>1? yes count=3


-------------------------------------------------------------------------------------------------------
Input: grid = [[1,1,0,0],[0,0,1,0],[0,0,1,0],[0,0,0,1]]
  0 1 2 3
0 1 1 0 0 
1 0 0 1 0
2 0 0 1 0
3 0 0 0 1

rows= [0 0 0 0]
cols = [0 0 0 0]

first pass:
grid[0][0]=1? rows=[1 0 0 0] cols = [1 0 0 0]
grid[0][1]=1? rows=[2 0 0 0] cols = [1 1 0 0]
grid[1][2]=1? rows=[2 1 0 0] cols = [1 1 1 0]
grid[2][2]=1? rows=[2 1 1 0] cols = [1 1 2 0]
grid[3][3]=1? rows=[2 1 1 1] cols = [1 1 2 1]

second pass:
grid[0][0]=1? rows[0]>1 or cols[0]>1? yes count=1
grid[0][1]=1? rows[0]>1 or cols[1]>1? yes count=2
grid[1][2]=1? rows[1]>1 or cols[2]>1? yes count=3
grid[2][2]=1? rows[2]>1 or cols[2]>1? yes count=4
grid[3][3]=1? rows[3]>1 or cols[3]>1? no

return count




"""

