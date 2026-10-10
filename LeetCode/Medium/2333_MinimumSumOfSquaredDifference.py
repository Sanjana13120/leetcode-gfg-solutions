"""
Problem Link : https://leetcode.com/problems/minimum-sum-of-squared-difference/
Platform     : LeetCode
Difficulty   : Medium
"""

class Solution:
    def minSumSquareDiff(
        self, nums1: list[int], nums2: list[int], k1: int, k2: int
    ) -> int:
        k = k1 + k2
        diff = []

        for num1, num2 in zip(nums1, nums2):
            diff.append(abs(num1 - num2))

        start = 0
        end = max(diff)

        while start < end:
            mid = start + (end - start) // 2
            ops = sum(max(0, d - mid) for d in diff)

            if ops <= k:
                end = mid

            else:
                start = mid + 1

        threshold = start

        ops = sum(max(0, d - threshold) for d in diff)
        k -= ops

        for i in range(len(diff)):
            if diff[i] > threshold:
                diff[i] = threshold

        for i in range(len(diff)):
            if k > 0 and diff[i] == threshold and threshold > 0:
                diff[i] -= 1
                k -= 1

        return sum(d * d for d in diff)


"""
tc: O(nlogM)
sc: O(n)
M is the maximum initial difference.

goal - Return the minimum sum of squared difference after modifying array nums1 at most k1 times and modifying array nums2 at most k2 times.

given nums1 and nums2
(nums1[i] - nums2[i)**2 we have to find and and add all of them 
but we have been given k1 and k2 we can either +1 or -1 to both of the arr based on k1 and k2

return min sum


optimal soln: binary search + greedy

Approach: Binary Search + Greedy
1. Calculate the absolute difference for each index and combine the operations: k = k1 + k2.
2. If sum(diff) <= k, return 0 because all differences can be reduced to zero.
3. Initialize the binary search range: start = 0, end = max(diff).
4. Calculate mid = (start + end) // 2.
5. Calculate the operations required to make every difference at most mid:
    ops = sum(max(0, d - mid) for d in diff)
6. If ops <= k, the threshold is achievable, so try a smaller threshold: end = mid.
    Otherwise, we need too many operations, so increase the threshold: start = mid + 1.
7. When the loop ends, start is the minimum achievable maximum difference (the threshold).
8. Reduce every difference greater than the threshold to the threshold, and subtract the operations used from k.
9. Use the remaining operations to reduce different values equal to the threshold by 1 each.
10. Return sum(d * d for d in diff).

---------------------------------------------------------------------------------------------------
Input: nums1 = [1,4,10,12], nums2 = [5,8,6,9], k1 = 1, k2 = 1

k1+k2=2

diff = [4 4 4 3]

start = 0 end = 4 mid = 2

ops = max(0,4-2) + max(0,4-2) + max(0,4-2) + max(0,3-2) = 2+2+2+1=6
6>=2

start= 3 end=4 mid=3
ops =max(0,4-3)+max(0,4-3)+max(0,4-3)+max(0,3-3)=1+1+1+0=3
3>=2

start=4 end=4 mid=4
4<4 stop

threshold = 4

ops = 0
k = 2 - 0 = 2
The differences remain: diff = [4, 4, 4, 3]
 
Use the remaining two operations to reduce two differences from 4 to 3: diff = [3, 3, 4, 3]

3**2 + 3**2 + 4**2 + 3**2 = 43

---------------------------------------------------------------------------------------------------
Approach: grreedy

        k = k1 + k2
        diff = []
        total = 0

        for num1, num2 in zip(nums1, nums2):
            diff.append(abs(num1 - num2))

        if sum(diff) <= k:
            return 0

        for i in range(k):
            max_idx = diff.index(max(diff))
            diff[max_idx] -= 1

        for num in diff:
            total += num * num

        return total


tc: O(nk)
sc: O(n)

--------------------------------------------------------------------------------------------
Input: nums1 = [1,4,10,12], nums2 = [5,8,6,9], k1 = 1, k2 = 1

k1+k2=2

abs = [4 4 4 3]

max is 4 so dec by 1 abs = [3 4 4 3] and k1+k2=1

again max is 4 so dec by 1 abs=[3 3 4 3]

now square 9+9+16+9=43

--------------------------------------------------------------------------------------------

Input: nums1 = [1,2,3,4], nums2 = [2,10,20,19], k1 = 0, k2 = 0
k1+k2=0

abs = [1 8 17 15]

since k1+k2=0

1+64+289+225= 579
--------------------------------------------------------------------------------------------
"""

