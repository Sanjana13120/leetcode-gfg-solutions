"""
Problem Link : https://leetcode.com/problems/subarray-sum-equals-k/
Platform     : LeetCode
Difficulty   : Medium
"""

class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        total=0
        count=0

        prefix= {0:1}
        
        for num in nums:
            total+=num

            if total-k in prefix:
                count+= prefix[total-k]

            prefix[total] = prefix.get(total,0)+1
        
        return count



'''
tc: O(n)
sc: O(n)

Input: nums = [1,2,3], k = 3

[1,2]  and [3]

total = 0
count=0
num=1

total=1

num=2
total=3 count=1

num=3
total=6 count=2

prefix = {0:1 1:1 3:1 6:1 }


nums= [0 0 0] k=0

total=0 count=0
prefix={0:1}

num=0 total=0 count=1
num=0 total=0 count=3
num=0 total=0 count=6

prefix={0:4}
'''
