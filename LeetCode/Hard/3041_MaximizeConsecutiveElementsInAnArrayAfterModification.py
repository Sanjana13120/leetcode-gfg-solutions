"""
Problem Link : https://leetcode.com/problems/maximize-consecutive-elements-in-an-array-after-modification/
Platform     : LeetCode
Difficulty   : Hard
"""

class Solution:
    def maxSelectedElements(self, nums: List[int]) -> int:
        nums.sort()
        dp = {}
        ans = 0

        for num in nums:
            dp[num + 1] = dp.get(num, 0) + 1
            dp[num] = dp.get(num - 1, 0) + 1
            ans = max(ans, dp[num], dp[num + 1])

        return ans


"""
tc: O(nlogn)
sc: O(n)
goal - Return the maximum number of elements which are consecutive.

conditions:
    you can increase the value of any element in the array by at most 1.

Approach: Dp

choice: either change or keep as is

base: dp = {}

state: dp[x] = max no of el ending at x

transition: dp[x] = dp.get(x-1,0)+1
            dp[x+1] = dp.get(x,0)+1


Input: nums = [2,1,5,1,1]

sort the num - 1 1 1 2 5
so we can increase idx 2 and 3 -> 1 1 2 3 5

dp={}
ans=0

num=1 dp[2]=1 dp[1]=1  dp = {1:1 2:1}  ans=max(0,1,1)=1
num=1 dp[1]=1 dp[2]=2  dp = {1:1 2:2}  ams=max(1,1,2)=2
num=1 dp[1]=1 dp[2]=2  dp= {1:1 2:2}   ans=max(2,1,2)=2
num=2 dp[2]=2 dp[3]=3  dp = {1:1 2:2 3:3}   ans = max(2,2,3)=3
num=5 dp[5]=1 dp[6]=1  dp = {1:1 2:2 3:3 5:1 6:1}  ans=maz(3,1,1)=3

return 3

"""

