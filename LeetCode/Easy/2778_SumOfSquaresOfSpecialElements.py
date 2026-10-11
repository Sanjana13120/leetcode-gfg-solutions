"""
Problem Link : https://leetcode.com/problems/sum-of-squares-of-special-elements/
Platform     : LeetCode
Difficulty   : Easy
"""

class Solution:
    def sumOfSquares(self, nums: List[int]) -> int:
        n = len(nums)
        total = 0

        for i,num in enumerate(nums):
            if n % (i+1) == 0:
                total += num * num

        return total


"""
tc: O(n)
sc: O(1)

goal - Return the sum of the squares of all special elements of nums.

approach: Array Traversal
1. Find the length of the array, n.
2. Iterate through the array using enumerate() to get each element's index i and value num.
3. Since Python uses zero-based indexing, use i + 1 to get the element's 1-based position.
4. Check whether n % (i + 1) == 0.
5. If the condition is true, add num * num to total.
6. Return total.

Input: nums = [1,2,3,4]

n =  4
i= 0, num=1 -- 4%1==0 total = 1**1 =1
i= 1, num=2 -- 4%2==0 total = 1+2**2=5
i= 2, num=3 --4%3!=0  total = 5
i= 3, num=4 -- 4%4==0 total = 5 + 4*4=21


-----------------------------------------------------------------

Input: nums = [2,7,1,19,18,3]

n=6

i=0, num=2 6%1==0 total=4
i=1, num=7 6%2==0 total=4+49=53
i=2, num=1 6%3==0 total=53+1=54
i=3, num=19 6%4!=0 
i=4, num=18 6%5!=0
i=5, num=3 6%6==0 total=54+9=63


"""

