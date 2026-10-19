"""
Problem Link : https://leetcode.com/problems/find-target-indices-after-sorting-array/
Platform     : LeetCode
Difficulty   : Easy
"""

class Solution:
    def targetIndices(self, nums: list[int], target: int) -> list[int]:
        less = 0
        equal = 0

        for i, num in enumerate(nums):
            if num < target:
                less += 1

            if num == target:
                equal += 1

        return list(range(less, less + equal))


"""
tc: O(n)
sc: O(n)

Input: nums = [1,2,5,2,3], target = 2

less=1
equal=2

range(1,3)
[1,2]

Input: nums = [1,2,5,2,3], target = 3
less=3
equal=1
list(3,4)
=[3]


Input: nums = [1,2,5,2,3], target = 5
less=4
eqaul=1
list(4,5)
=[4]



--------------------------------------------------------------------------------------------------
class Solution:
    def targetIndices(self, nums: list[int], target: int) -> list[int]:
        res = []
        nums.sort()

        for i, num in enumerate(nums):
            if num == target:
                res.append(i)

        return res
        

tc: O(nlogn)
sc: O(n)

goal - Return a list of the target indices of nums after sorting nums in non-decreasing order. If there are no target indices, return an empty list. T


Input: nums = [1,2,5,2,3], target = 2

after sort 
1 2 2 3 5



"""

