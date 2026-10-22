"""
Problem Link : https://leetcode.com/problems/minimum-operations-to-sort-a-permutation/
Platform     : LeetCode
Difficulty   : Medium
"""

class Solution:
    def minOperations(self, nums: List[int]) -> int:
        
        n = len(nums)

        if n==1:
            return 0

        start = nums.index(0)
        asc = True
        desc = True

        for i in range(1, n):
            val = nums[(start + i) % n]

            if val != i:
                asc = False

            if val != n - i:
                desc = False

        if not asc and not desc:
            return -1

        if asc:
            return min(start, n - start + 2)

        return min(n - start, start + 2)


"""
goal -  find the min num of opr to sort the arr 

conditions:

1. Reverse the entire array.
2. move fist ele to last idx and shift remaining to the left


Approach:


Input: nums = [0,2,1]

so sorting nums=[0,1,2]

move 0 to last -> [2,1,0]
then rev --> [0,1,2]

n=3
start=0
asc=desc=T

i=1 val=nums[(start + i) % n] =2!=1 T asc=F 2!=2 T desc=T
i=2 val=1 1!=2? T asc=F 1!=1 F desc=T

return min(3, 2)=2


------------------------------------------------------------------------------------


Input: nums = [1,0,2]

rev --> [2,0,1]
move 2 to last -->[0,1,2]


n=3
start=1
asc=desc=T

i=1 val=nums[(start + i) % n] = 2!=1?T so asc=F no 2!=2? F
i=2 val=1!=2? T asc=F 2!=2? F

if asc:
    return min(start,n-start+2)

return min(n-start, start+2)

min(2,3)=2

------------------------------------------------------------------------------------
Input: nums = [2,0,1,3]

n=4
start=1

i=1 val=1 1!=1? F asc=T 1!=3 desc=F
i=2 val=3 3!=2? T asc=F 3!=2? desc=F
i=3 val=2 2!=3? T asc=F 2!=1? desc=f

if not asc and not desc? T & T? return -1
"""

