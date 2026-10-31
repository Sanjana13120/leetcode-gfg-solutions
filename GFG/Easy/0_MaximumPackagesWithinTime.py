"""
Problem Link : https://practice.geeksforgeeks.org/problems/bird-and-maximum-fruit-gathering0509/1
Platform     : GFG
Difficulty   : Easy
"""

class Solution:
    def maxPackages(self, arr: list[int], totalTime: int) -> int:
        # code here
        k = min(len(arr), totalTime)
        windowsum = sum(arr[: k])
        maxsum = windowsum

        for i in range(k, len(arr)):
            windowsum += arr[i]

            windowsum -= arr[i - k]

            maxsum = max(maxsum, windowsum)

        return maxsum

'''
tc: O(n)
sc: O(1)

goal - find the maximum number of packages the agent can deliver within totalTime.

Approach: Fixed-Size Sliding Window

1. Since visiting each location takes 1 unit of time, the agent can visit at most totalTime consecutive locations.
2. Calculate the effective window size: k = min(len(arr), totalTime)
3. Calculate the sum of the first k elements. This represents the packages delivered in the first window.
4. Initialize maxsum with the first window's sum.
5. Slide the window one position to the right:
    - Add the incoming element (arr[i]).
    - Remove the outgoing element (arr[i-k]).
    - Update the maximum sum.
6. Repeat until all possible windows have been considered.
7. Return maxsum, which represents the maximum number of packages deliverable within the given time.

Input: arr[] = [2, 1, 3, 5, 0, 1, 4], totalTime = 3

2 1 3 5 0 1 5
            i

k = 3
windowsum = 2 + 1+3 = 6 arr[: k]
maxsum = 6

nowstart from k to len(arr)
i = 3
    add 5 to windowsum = 11 and remove 2
    windowsum = 9
    maxsum = max(6, 9) = 9

i = 4
    windowsum = 9
    sub 1 windowsum = 8
    maxsum = max(8, 9) = 9

i = 5
    windowsum = 9
    sub 3 windowsum = 6
    maxsum = max(6, 9) = 9

i = 6
    windowsum = 11
    sub 5 windowsum = 6
    maxsum = max(6, 9) = 9

return maxsum = 9

------------------------------------------------------------------------------------------------------

Input: arr[] = [1, 6, 2, 5, 3, 4], totalTime = 2

1 6 2 5 3 4
          i

k = 2
windowsum = sum(arr[: 2]) = 7
maxsum = 7

i = 2
    windowsum = 9
    sub 1 windowsum = 8
    maxsum = max(7, 8) = 8

i = 3
    windowsum = 13
    sub 6 windowsum = 7
    maxsum = max(7, 8) = 8

i = 4
    windowsum = 10
    sub 2 windowsum = 8
    maxsum = max(8, 8) = 8

i = 5
    windowsum = 12
    sub 5 windowsum = 7
    maxsum = max(7, 8) = 8

return maxsum = 8

'''

