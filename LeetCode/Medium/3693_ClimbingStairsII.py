"""
Problem Link : https://leetcode.com/problems/climbing-stairs-ii/
Platform     : LeetCode
Difficulty   : Medium
"""

class Solution:
    def climbStairs(self, n: int, costs: List[int]) -> int:
        dp = [float("inf")] * (n + 1)
        dp[0] = 0

        for j in range(1, n + 1):
            for i in range(j - 1, max(-1, j - 4), -1):
                dp[j] = min(dp[j], dp[i] + costs[j - 1] + ((j - i) ** 2))

        return dp[n]


"""
tc: O(n×3) = O(3n) = O(n)
sc: O(n)

goal - Return the minimum total cost to reach step n.

conditions:
    1. we can jump only to step i+1 or i+2 or i+3
    2. cost jumping from i to j = costs[j-1] + (j - i)^2
    3. start from step 0 with cost = 0.

Approach - DP

base: dp[0]=0
state: dp[j] - min cost to reach step j from step 0
Previous positions: j-1, j-2, j-3.
transition: dp[j] = min(dp[j], dp[i] + costs[j-1] + (j - i)^2)
        i represents a valid previous step between j-3 and j-1.

return dp[n]

Input: n = 4, costs = [1,2,3,4]

dp = [0, ∞, ∞, ∞, ∞]

j=1 i=0
    dp[1]= min(dp[1], dp[0]+cost[0]+1) = min(inf, 2)=2

j=2 i=0,1
    i=0 -- dp[2] = min(inf,0+2+4)=6
    i=1 -- dp[2]= min(6, 2+2+1)=5

j=3 i=0,1,2
    i=0 -- dp[3] = min(inf,0+3+9) = 12
    i=1 -- dp[3] = min(12, 2+3+4) = 9
    i=2 -- dp[3] = min(9, 5+3+1) = 9

j=4 i=3,2,1
    i=1 -- dp[4] = min(inf, 2+4+9) = 15
    i=2 -- dp[4] = min(15, 5+4+4) = 13
    i=3 -- dp[4] = min(13, 9+4+1) = 13

dp = [0, 2, 5, 9, 13]

reutrn dp[4]==13

-----------------------------------------------------------------------------------------------------------------


"""

