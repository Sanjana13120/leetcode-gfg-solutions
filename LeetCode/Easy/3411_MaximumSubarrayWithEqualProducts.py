"""
Problem Link : https://leetcode.com/problems/maximum-subarray-with-equal-products/
Platform     : LeetCode
Difficulty   : Easy
"""

from math import gcd, lcm

class Solution:
    def maxLength(self, nums: List[int]) -> int:
        n = len(nums)
        ans = 0

        for i in range(n):
            prod = 1
            g = 0
            l = 1

            for j in range(i, n):
                prod *= nums[j]
                g = gcd(g, nums[j])
                l = lcm(l, nums[j])

                if prod == g * l:
                    ans = max(ans, j - i + 1)

        return ans


"""
tc: O(n**2logm)
sc: O(1)


goal- Return the length of the longest product equivalent subarray of nums.

product equivalent --> prod(arr) == lcm(arr) * gcd(arr)

Approach:


Input: nums = [2, 3, 4]

0 1 2
2 3 4


i=0
prod=1 g=0 l=1
    j=0   prod=2 g=2 l=2   2!=4
    j=1   prod=6 g=1 l=6   6==6 ans=2
    j=2   prod=24 g=1 l=12  ans=2

i=1
prod=1 g=0 l=1
    j=1 prod=3 g=3 l=3 3!=9 ans=2
    j=2 prod=12 g=1 l=12 12==12 ans=2

return ans=2


"""

