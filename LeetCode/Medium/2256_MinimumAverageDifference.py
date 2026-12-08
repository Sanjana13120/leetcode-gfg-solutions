"""
Problem Link : https://leetcode.com/problems/minimum-average-difference/
Platform     : LeetCode
Difficulty   : Medium
"""

class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        leftsum = 0
        rightsum = sum(nums)
        n = len(nums)
        idx = 0
        min_diff = float("inf")

        for i in range(n):
            leftsum += nums[i]
            rightsum -= nums[i]

            leftavg = leftsum // (i+1)
            rightavg = 0 if i == n-1 else rightsum//(n-i-1)
            diff = abs(leftavg - rightavg)

            if diff < min_diff:
                min_diff = diff
                idx = i

        return idx 
        

'''
tc: O(n)
sc: O(1)

Goal:
    Find the index where the absolute difference between the left average and right average is minimum.

Approach: Prefix Sum + Suffix Sum (Running Sum)

- Use prefix sum and suffix sum concepts without creating separate arrays.
- Initialize rightsum with sum(nums), which gives the total sum of the array.
- Traverse the array and maintain two running sums:
    1. leftsum  -> Sum of elements from index 0 to i.
    2. rightsum -> Sum of elements from index i+1 to n-1.
- At each index:
    1. Add the current element to leftsum.
    2. Subtract the current element from rightsum.
    3. Calculate left average using i+1 elements.
    4. Calculate right average using n-i-1 elements.
    5. If there are no elements on the right, consider right average as 0.
    6. Calculate the absolute difference between averages.
    7. Update min_diff and idx if a smaller difference is found.
- Use < instead of <= to ensure that the smallest index is returned when multiple indices have the same
    minimum difference.



Input: nums = [2,5,3,9,5,3]

0 1 2 3 4 5
2 5 3 9 5 3
i

leftsum = 0
rightsum = sum(nums) = 27
min_diff = float("inf")
n=6
idx=0

i=0 num=2
    leftsum = 2        rightsum = 27-2=25
    leftavg = 2//1=2   rightavg = 25//5=5
    diff  = abs(2-5)=3
    3<inf? yes so min_diff = 3 idx=0

i=1 num=5
    leftsum=7           righsum=20
    leftavg = 7//i+1 = 7//2=3 rightavg = 20//4=5
    diff = 3-5=2
    2<3? yes min_diff = 2 idx=1

i=2 num=3
    leftsum=10          rightsum=17
    leftavg = 10//3= 3  rightavg= 17//3=5
    diff=3-5=2
    2<2? nope

i=3 num=9
    leftsum=19          rightsum= 8
    leftavg=19//4=4     rightavg=8//2=4
    diff=4-4-0
    0<2? yes min_diff=0 idx=3

i=4 num=5
    leftsum=24          rightsum=3
    leftavg=24//5=4     rightavg=3//1=3
    diff=4-3=1
    1<0? nope

i=5 num=3
    leftsum=27          rightsum=0
    leftavg=27//6=4     rightavg=0 if i==n-1
    diff= 4-0=4
    4<0?nope

return idx=3

'''
