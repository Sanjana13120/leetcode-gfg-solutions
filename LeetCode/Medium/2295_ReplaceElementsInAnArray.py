"""
Problem Link : https://leetcode.com/problems/replace-elements-in-an-array/
Platform     : LeetCode
Difficulty   : Medium
"""

class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        freq = {}
        for i, num in enumerate(nums):
            freq[num] = i

        for old, new in operations:
            idx = freq[old]
            nums[idx] = new
            freq[new] = idx
            del freq[old]

        return nums


"""
tc: O(n) + O(m) = O(n+m)
sc: O(n)

goal - Apply each replacement operation to nums and return the modified array.

Approach: Hash Map (Value → Index Mapping)
- Build a dictionary mapping each number to its index in nums.
- For every operation (old, new):
    1. Get the index of old using the dictionary.
    2. Replace nums[index] with new.
    3. Update the dictionary by adding new -> index.
    4. Remove the old -> index mapping.
- Return the modified nums array.

Input: nums = [1,2,4,6], operations = [[1,3],[4,7],[6,1]]

freq = {1:0 2:1 4:2 6:3}
so first form freq where we no idx and num?

[1,3]
    old,new= 1,3
    idx = freq[old]=0
    nums[idx] = new -> nums[0]=3 -->  [3 2 4 6]
    freq[new] = idx {1:0 2:1 4:2 6:3 3:0}
    del freq[old]   {2:1 4:2 6:3 3:0}

[4,7]
    old, new = 4, 7
    idx = freq[old]=2
    nums[2]=7  [3 2 7 6]
    freq[7]=2  {2:1 4:2 6:3 3:0, 7:2}
    del freq[4] {2:1 6:3 3:0, 7:2}

[6,1]
    old,new=6,1
    idx = freq[old]=3
    nums[3]=1  [3 2 7 1]
    freq[1]=3  {2:1 6:3 3:0, 7:2 1:3}
    del freq[6] {2:1 3:0, 7:2 1:3}

return nums = [3 2 7 1]



"""

