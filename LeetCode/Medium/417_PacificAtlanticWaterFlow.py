"""
Problem Link : https://leetcode.com/problems/pacific-atlantic-water-flow/
Platform     : LeetCode
Difficulty   : Medium
"""

class Solution:
    def pacificAtlantic(self, heights: list[list[int]]) -> list[list[int]]:
        p_visited = set()
        a_visited = set()

        rows = len(heights)
        cols = len(heights[0])

        def dfs(r, c, visit, curr_height):
            if (
                (r, c) in visit
                or r < 0
                or c < 0
                or r >= rows
                or c >= cols
                or heights[r][c] < curr_height
            ):
                return

            visit.add((r, c))
            dfs(r - 1, c, visit, heights[r][c])
            dfs(r + 1, c, visit, heights[r][c])
            dfs(r, c - 1, visit, heights[r][c])
            dfs(r, c + 1, visit, heights[r][c])

        # left-right
        for r in range(rows):
            dfs(r, 0, p_visited, heights[r][0])
            dfs(r, cols - 1, a_visited, heights[r][cols - 1])

        # top-bottom
        for c in range(cols):
            dfs(0, c, p_visited, heights[0][c])
            dfs(rows - 1, c, a_visited, heights[rows - 1][c])

        res = []

        for r in range(rows):
            for c in range(cols):
                if (r, c) in p_visited and (r, c) in a_visited:
                    res.append([r, c])

        return res


"""
tc: O(r*c)
sc: O(r*c)

goal - Return a 2D list of grid coordinates result where result[i] = [ri, ci] denotes that rain water can flow from cell (ri, ci) to both the Pacific and Atlantic oceans.

top - [0,c]
bottom - [rows-1,c]
left - [r,0]
right - [r,cols-1]

pacific- topleft
atlantic - bottomright

water can flow up, down, left, right if  neighboring cell's height is less than or equal to the current cell's height. 

neighbor >= curr

approach: DFS
so wel do reverse water flow 

p_visited= {}
a_visited = {} 



"""

