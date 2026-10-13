"""
Problem Link : https://leetcode.com/problems/maximum-alternating-sum-of-squares/
Platform     : LeetCode
Difficulty   : Medium
"""

class Solution:
    def maxAlternatingSum(self, nums: List[int]) -> int:

        nums = sorted(x * x for x in nums)

        left = 0
        right = len(nums) - 1
        sign = 1
        score = 0

        while left <= right:
            if sign == 1:
                score += sign * nums[right]
                right-=1
            else:
                score += sign * nums[left]
                left+=1

            sign *= -1

        return score


"""
tc: O(nlogn)
Squaring: O(n) 
Sorting: O(n log n) 
Two-pointer traversal: O(n)

sc: O(n)
sorted() creates a new list containing the squared values.


goal - find maximum possible alternating score of nums after rearranging its elements.

conditions:
    1. rearrange the elements in any order.
    2. score = arr[0]2 - arr[1]2 + arr[2]2 - arr[3]2 + ...

approach: Greedy + Two Pointers

1. Square every element and sort the squared values in ascending order.
2. initialse left and right pointers and sign=1
3. Even-indexed positions contribute positively.  -> sign = 1
   Odd-indexed positions contribute negatively.  -> sign = -1
4. While left <= right:
        If sign == 1, add the largest remaining square to score and decrement right.
        else, subtract the smallest remaining square from score and increment left.
        Flip the sign using sign *= -1.
5. Return score.

-------------------------------------------------------------------------------------------------------------

Input: nums = [1,2,3]

square = [1,4,9]

score= 0
left = 0 
right = 2
sign = 1

sign==1? so score+=1*9=9 right=1 then sign=-1
sign=-1 ? so score+= -1*nums[left] = 9+-1*1=8 and left=2 sign = 1
sign==1 ? so score+=1*nums[right] = 8+1*4=12

-------------------------------------------------------------------------------------------------------------

Input: nums = [1,-1,2,-2,3,-3]

0 1 2 3 4 5
1 1 4 4 9 9 
    lr

sign =1
left=0 right=5
score= 1*9=9

left=0 right=4 sign =-1
score = 9+ -1*1=8

left=1 right=4 sign=1
score=8+1*9=17

left=1 right=3 sign=-1
score =17+ -1*1=16

left=2 right=3 sign=1
score = 16+1*4=20

left=2 right=2 sign=-1
score= 20+-1*4=20-4=16

return score=16

"""

