"""
Problem Link : https://leetcode.com/problems/count-islands-with-total-value-divisible-by-k/
Platform     : LeetCode
Difficulty   : Medium
"""

class Solution:
    def countIslands(self, grid: List[List[int]], k: int) -> int:
        rows = len(grid)
        cols = len(grid[0])
        count = 0

        def dfs(i, j):
            if i < 0 or j < 0 or i >= rows or j >= cols or grid[i][j] == 0:
                return 0

            s = grid[i][j]
            grid[i][j] = 0

            return s + dfs(i - 1, j) + dfs(i + 1, j) + dfs(i, j - 1) + dfs(i, j + 1)

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] != 0:
                    total = dfs(i, j)

                    if total % k == 0:
                        count += 1

        return count


"""
tc: O(rows*cols)
sc: O(rows*cols)

goal - Return the number of islands with a total value divisible by k.

approach: dfs
1. Loop over every cell. If grid[i][j] != 0, start DFS.
2. In DFS, explore the four directions: up, down, left, and right.
3. Mark each visited cell as 0 to avoid visiting it again.
4. If the cell is out of bounds or contains 0, return 0.
5. Add the values of all connected non-zero cells to calculate the island's total sum.
6. If total % k == 0, increment count.
7.Return count.

Input: grid = [[0,2,1,0,0],[0,5,0,0,5],[0,0,1,0,0],[0,1,4,7,0],[0,2,0,0,8]], k = 5


  0 1 2 3 4 
0 0 2 1 0 0
1 0 5 0 0 5
2 0 0 1 0 0
3 0 1 4 7 0
4 0 2 0 0 8

count=0

2!=0? yes
dfs(0,1)
    mark as 0
    up - na
    left-0 
    right =1 dfs(0,2)
        mark as 0
        up-na
        left, right,bottom =0
    bottom = 5 dfs(1,1)
        mark as 0
        up,left,bottom,right=0
    return 8
total=8 --> 8%5==0? no count=0

i=1 j=4
5!=0? yes
dfs(1,4)
    mark as 0
    up,left,right,dowen=0
    return 5

total=5%5==0? count=1

i=2 j=2
1!=0? yes
dfs(2,2)
    mark as 0 
    up, left,right=0
    down=4 dfs(3,2)
        mark as 0
            down,up=0
            left=1
                dfs(3,1)
                    mark as 0
                    left, right, up- 0
                    down=2 dfs(4,1)
                        mark as 0
                        up,left,right=0
                        down=NA
            right=9 dfs(3,3)
                mark as 0
                left, right, up, down=0
        return 15
total=15%5==0? yes count=2
                

i=4 j=4
8!=0
dfs(4,4)
    mark as 0
    up,down,left,right=0
total=8%5!=0 count=2
        


  0 1 2 3 4 
0 0 0 0 0 0
1 0 0 0 0 0
2 0 0 0 0 0
3 0 0 0 0 0
4 0 0 0 0 0




"""

