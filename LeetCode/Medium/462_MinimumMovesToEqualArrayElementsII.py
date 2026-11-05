"""
Problem Link : https://leetcode.com/problems/minimum-moves-to-equal-array-elements-ii/
Platform     : LeetCode
Difficulty   : Medium
"""

class Solution:
    def minMoves2(self, nums: list[int]) -> int:
        nums.sort()
        diff = 0

        mid = nums[len(nums) // 2]

        for num in nums:
            diff += abs(mid - num)

        return diff


"""
tc: O(nlogn)
sc: O(1)

goal -  return the minimum number of moves required to make all array elements equal.
condition - you can increment or decrement an element of the array by 1.


Input: nums = [1,2,3]

2 2 3
2 2 2

1 2 3

n=3
mid=2
so we to make all nums=2

2-1=1
2-2=0
3-2=1

1+1=2

-------------------------------------------------------------------------------------------------------------


Input: nums = [1,10,2,9]

2 10 2 9
2 9 2 9
3 9 2 9
4 9 2 9
5 9 2 9
6 9 2 9
7 9 2 9
8 9 2 9
9 9 2 9
9 9 3 9
9 9 4 9 
9 9 5 9
9 9 6 9
9 9 7 9
9 9 8 9
9 9 9 9

1 2 9 10

n=4
mid=2 or 9
we choose either to make allnum=2 or all num=9

choose 2
2-1=1
2-2=0
9-2=7
10-2=8

1+0+7+8=16

choose 9
9-1=8
9-2=7
9-9=0
10-9=1

8+7+0+1=16


"""

