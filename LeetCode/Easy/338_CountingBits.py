"""
Problem Link : https://leetcode.com/problems/counting-bits/
Platform     : LeetCode
Difficulty   : Easy
"""

class Solution:
    def countBits(self, n: int) -> list[int]:
        # optimal soln - DP

        dp = [0]*(n+1)

        for i in range(1,n+1):
            dp[i]=dp[i//2]+(i%2)

        return dp
            
        # ans = [0] * (n + 1)

        # for i in range(n + 1):
        #     # ans.append(bin(i).count("1"))
        #     num = i

        #     while num != 0:
        #         ans[i] += 1
        #         num &= num - 1

        # return ans


"""
tc: O(nlogn)
sc: O(n)

ans = [0 0 0]

i=0
    num=0
    ans[0]=0

i=1 
    num=1
    ans[1]=1
    num = 1&0=0

i=2
    num=2
    ans[2]=1
    num=2&1=0

ans=[0,1,1]

i=3
    num=3
    ans[3]=1
    num=3&2=2
    ans[3]=2
    num=2&1=0

ans=[0 1 1 2]
"""

