"""
Problem Link : https://leetcode.com/problems/minimum-score-by-changing-two-elements/
Platform     : LeetCode
Difficulty   : Medium
"""

class Solution:
    def minimizeSum(self, nums: List[int]) -> int:
        n = len(nums)
        nums.sort()

        a = nums[n - 1] - nums[2]
        b = nums[n - 2] - nums[1]
        c = nums[n - 3] - nums[0]

        return min(a, b, c)


"""
tc: O(nlogn)
sc: O(1)

Approach:
1. Sort the array.
2. We can change any 2 elements to any value.
3. After sorting, there are only 3 possible cases:

   Case 1: Change the two smallest elements
           Remaining elements: nums[2] ... nums[n-1]
           Score = nums[n-1] - nums[2]

   Case 2: Change the two largest elements
           Remaining elements: nums[0] ... nums[n-3]
           Score = nums[n-3] - nums[0]

   Case 3: Change one smallest and one largest
           Remaining elements: nums[1] ... nums[n-2]
           Score = nums[n-2] - nums[1]

4. Calculate all 3 scores.
5. Return the minimum score.
Input: nums = [1,4,7,8,5]

n=5
sort - 1 4 5 7 8

change the two smallest - 1 and 4
so remaining 5 7 8-- 8-5=3

change the two largest - 7 and 8
so remaining 1 4 5 -- 5-1=4

change 1 small and 1 large -- 1 amd 8
so remaining 4 5 7 -- 7-4=3

min is 3

----------------------------------------------------------------------------------------------------------------

Input: nums = [1,4,3]

sort 1 3 4
n=3

nums[2]-nums[2]=4-4=0
nums[1]-nums[1]=3-3=0
nums[0]-nums[0]=1-1=0


"""

