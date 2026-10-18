"""
Problem Link : https://leetcode.com/problems/minimum-swaps-to-sort-by-digit-sum/
Platform     : LeetCode
Difficulty   : Medium
"""

class Solution:
    def minSwaps(self, nums: List[int]) -> int:
        swap = defaultdict(list)

        for i, num in enumerate(nums):
            total = 0
            org = num

            while num != 0:
                total += num % 10
                num //= 10

            swap[total].append((org, i))

        keys = sorted(swap)

        arr = []
        for key in keys:
            swap[key].sort()
            arr.extend(swap[key])

        visited = [False] * len(nums)
        ans = 0

        for i in range(len(nums)):
            if visited[i] or arr[i][1] == i:
                continue

            j = i
            cycle = 0

            while not visited[j]:
                visited[j] = True
                j = arr[j][1]
                cycle += 1

            ans += cycle - 1

        return ans


"""
tc: O(nlogn)
sc: O(n)

goal - Return the minimum number of swaps required to rearrange nums into this sorted order.

approach:
1. find the sum of digit
2. based on sum we have to sort in inc order
3. count the min swap required to rearrange nums


Input: nums = [37,100]

3+7=9
1+0+0=1

100,37


swap = {10: [37], 1: [100]})

keys = [1, 10]


"""

