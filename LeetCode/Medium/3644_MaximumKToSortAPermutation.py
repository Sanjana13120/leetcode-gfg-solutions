"""
Problem Link : https://leetcode.com/problems/maximum-k-to-sort-a-permutation/
Platform     : LeetCode
Difficulty   : Medium
"""

class Solution:
    def sortPermutation(self, nums: List[int]) -> int:
        
        ans = -1

        for i, num in enumerate(nums):
            if i!=num:
                ans&=num

        return ans if ans!=-1 else 0

'''

tc: O(n)
sc: O(1)

goal -  Return the maximum value of k such that the array can be sorted else 0

Approach:

1. Initialize ans = -1.
2. Traverse the array using enumerate() to get each element's index and value.
3. If i != num, the element is misplaced, so update ans using bitwise AND: ans &= num.
4. Return ans if any misplaced elements were found; otherwise, return 0

Input: nums = [0,3,2,1]

1 and 3 is not in correct pos 
so 3 & 1 = 1

ans=-1

i=0  0!=0? F
i=1  3!=1? T ans=-1&3=3
i=2  2!=2? F
i=3  1!=3? T ans=3&1=1

-------------------------------------------------------------------------------------------------

Input: nums = [0,1,3,2]

2 and 3 not in correct pos
3&2=2 

ans=-1

i=0     0!=0? F
i=1     1!=1? F
i=2     3!=2? T ans=-1&3=3
i=3     2!=3? T ans=3&2=2

-------------------------------------------------------------------------------------------------

Input: nums = [3,2,1,0]

i=0     0!=3? T ans=-1&3=3
i=1     1!=2? T ans=3&2=2
i=2     2!=1? T ans=2&1=0
i=3     3!=0? T ans=0&0=0



'''
