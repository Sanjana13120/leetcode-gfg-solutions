"""
Problem Link : https://leetcode.com/problems/longest-strictly-increasing-or-strictly-decreasing-subarray/
Platform     : LeetCode
Difficulty   : Easy
"""

class Solution:
    def longestMonotonicSubarray(self, nums: List[int]) -> int:
        n = len(nums)

        inc = 1
        dec = 1
        ans = 1

        for i in range(n - 1):
            if nums[i] < nums[i + 1]:
                inc += 1
                dec = 1
            elif nums[i] > nums[i + 1]:
                dec += 1
                inc = 1
            else:
                inc = 1
                dec = 1

            ans = max(ans, inc, dec)

        return ans


"""
tc: O(n)
sc: O(1)

goal - Return the length of the longest subarray of nums which is either strictly increasing or strictly decreasing.

Approach: Single Pass (Two Counters)
Intuition:
Instead of generating all possible subarrays, traverse the array once and compare adjacent elements to track increasing and decreasing streaks.

Variables:
- inc = 1: Current increasing subarray length.
- dec = 1: Current decreasing subarray length.
- ans = 1: Maximum length found so far.

Logic:
1. Traverse the array and compare nums[i] with nums[i+1].
2. If nums[i] < nums[i+1]:
   - Increment inc.
   - Reset dec = 1.
3. If nums[i] > nums[i+1]:
   - Increment dec.
   - Reset inc = 1.
4. If nums[i] == nums[i+1]:
   - Reset both inc and dec to 1 because neither streak can continue.
5. After every comparison, update:   ans = max(ans, inc, dec)
6. Return ans.

Why reset to 1?
When a streak breaks, the current element can start a new subarray of length 1.

-------------------------------------------------------------------------------------------------------------------
Input: nums = [1,4,3,3,2]

inc=1 dec=1 ans=1

1<4 inc=2 dec=1  ans=2
4>3 inc=1 dec=2  ans=2
3=3 inc=1 dec=1  ans=2
3>2 inc=1 dec=2  ans=2

-------------------------------------------------------------------------------------------------------------------
Input: nums = [3,3,3,3]

inc=1 dec=1 ans=1

3=3 inc=0 dec=0 ans=1
3=3 inc=0 dec=0 ans=1
3=3 inc=0 dec=0 ans=1

-------------------------------------------------------------------------------------------------------------------
Input: nums = [3,2,1]
inc=1 dec=1 ans=1

3>2 inc=1 dec=2 ans=2
2>1 inc=1 dec=3 ans=3


"""

