"""
Problem Link : https://leetcode.com/problems/minimum-moves-to-equal-array-elements-iii/
Platform     : LeetCode
Difficulty   : Easy
"""

class Solution:
    def minMoves(self, nums: List[int]) -> int:
        largest = max(nums)
        diff = 0

        for num in nums:
            diff += largest - num

        return diff


"""
tc: O(n)
sc: O(1)

goal - Return the minimum total number of moves required so that all elements in nums become equal.

Input: nums = [2,1,3]

maxele=max(nums)

3-2=1
3-1=2
3-3=0

return 1+2=3

-------------------------------------------------------------------------------------------------------------

Input: nums = [4,4,5]

5-4=1
5-4=1
5-5=0

return 1+1=2



"""

