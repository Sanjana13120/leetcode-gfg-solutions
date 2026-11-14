"""
Problem Link : https://leetcode.com/problems/minimum-positive-sum-subarray/
Platform     : LeetCode
Difficulty   : Easy
"""

class Solution:
    def minimumSumSubarray(self, nums: List[int], l: int, r: int) -> int:
        left = 0
        minsum = float("inf")
        n=len(nums)

        for i in range(n):
            currsum = 0
            for j in range(i,min(n,i+r)):
                currsum += nums[j]

                if l <= j - i + 1 <= r and currsum > 0:
                    minsum = min(minsum, currsum)

        return minsum if minsum != float("inf") else -1


"""
tc: O(n*r)
sc: O(1)

goal -  find the minimum sum of a subarray whose size is between l and r (inclusive) and whose sum is greater than 0. If no such subarray exists, return -1.

Approach: Sliding window


Input: nums = [3, -2, 1, 4], l = 2, r = 3

windowsize can be 2 or 3
minsum =inf

0  1 2 3
3 -2 1 4

i=0
    j=0 currsum=3 minsum=inf
    j=1 currsum=1 minsum=1
    j=2 currsum=2 minsum=1

i=1
    j=1 currsum=0 minsum=1
    j=2 currsum=1 minsum=1
    j=3 currsum=5 minsum=1

i=2
    j=2 currsum=1 minsum=1
    j=3 currsum=5 minsum=1

i=3 
    j=3 currsum=4 minsum=1

return minsum=1
-----------------------------------------------------------------------------------
Input: nums = [-2, 2, -3, 1], l = 2, r = 3

-2 2 -3 1

i=0
    j=0 currsum=-2 minsum=inf
    j=1 currsum=0 minsum=inf
    j=2 currsum=-3 minsum=inf

i=1 
    j=1 currsum=2 minsum=inf
    j=2 currsum=-1 minsum=inf
    j=3 currsum=0 minsum=inf

i=2
    j=2 currsum=-3 minsum=inf
    j=3 currsum=-2 minsum=inf

i=3
    j=3 currsum=1 minsum=inf

return  minsum=inf
-----------------------------------------------------------------------------------
Input: nums = [1, 2, 3, 4], l = 2, r = 4

0 1 2 3
1 2 3 4

i=0
    j=0 currsum=1 minsum=inf
    j=1 currsum=3 minsum=3
    j=2 currsum=6 minsum=3
    j=3 currsum=10 minsum=3

i=1
    j=1 currsum=2 minsum=3
    j=2 currsum=5 minsum=3
    j=3 currsum=9 minsum=3

i=2
    j=2 currsum=3 minsum=3
    j=3 currsum=7 minsum=3

i=3
    j=3 currsum=4 minsum=3

"""

