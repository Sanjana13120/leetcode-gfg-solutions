"""
Problem Link : https://leetcode.com/problems/minimum-moves-to-equal-array-elements/
Platform     : LeetCode
Difficulty   : Medium
"""

class Solution:
    def minMoves(self, nums: list[int]) -> int:
        return sum(nums) - (min(nums) * len(nums))
        

'''
tc: O(n)
sc: O(1)

goal - return the minimum number of moves required to make all array elements equal.

condition:
In one move, you can increment n - 1 elements of the array by 1.

Approach: Mathematical Observation

Key observation:
- In one move, we increment n-1 elements by 1.
- This is mathematically equivalent to decrementing one element by 1.
- Instead of incrementing n-1 elements, imagine decrementing one element.
- To minimize moves, reduce every element to the minimum element in the array.

Formula
Total moves = sum(nums) - (min(nums) * len(nums))

Input: nums = [1,2,3]
n=3
so i can increment 2 ele of array by 1

6 - (1*3)=3

Input: nums = [1,1,1]
3-(1*3)=0

'''
