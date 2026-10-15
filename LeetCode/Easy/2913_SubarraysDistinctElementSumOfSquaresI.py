"""
Problem Link : https://leetcode.com/problems/subarrays-distinct-element-sum-of-squares-i/
Platform     : LeetCode
Difficulty   : Easy
"""

class Solution:
    def sumCounts(self, nums: List[int]) -> int:
        ans=0
    
        for i in range(len(nums)):
            seen=set()
            for j in range(i,len(nums)):
                    
                seen.add(nums[j])
                ans+=len(seen)*len(seen)

        return ans

        


'''
tc: O(n^2)
sc: O(n)

goal - Return the sum of the squares of distinct counts of all subarrays of nums


approach:

1. generate all possible distinct combinations subarrays
2. for each subarr
    find the distinct subarray
3. square and add to ans

Input: nums = [1,2,1]

seen={}

i=0
    j=0 seen={1} ans=1
    j=1 seen={1,2} ans=5
    j=2 seen={1,2} ans=9

i=1
    j=1 seen={2} ans=10
    j=2 seen={2,1} ans=14

i=2 
    j=2 seen={1} ans=15



'''
