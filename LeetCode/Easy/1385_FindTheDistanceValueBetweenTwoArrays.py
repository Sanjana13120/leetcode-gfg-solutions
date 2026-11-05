"""
Problem Link : https://leetcode.com/problems/find-the-distance-value-between-two-arrays/
Platform     : LeetCode
Difficulty   : Easy
"""

import bisect
class Solution:
    def findTheDistanceValue(self, arr1: list[int], arr2: list[int], d: int) -> int:

        # optimal

        arr2.sort()
        count = 0

        for num1 in arr1:
            lower = num1 - d
            upper = num1 + d

            idx = bisect.bisect_left(arr2, lower)

            if idx == len(arr2) or arr2[idx] > upper:
                count += 1

        return count

        


"""
goal- return the distance value between the two arrays.

Distance condition:
For every arr1[i], there should NOT exist any arr2[j] such that abs(arr1[i] - arr2[j]) <= d

Approach: Sorting + Binary Search
1. Sort arr2so we can apply binary search.
2. Initialize count = 0
3. Traverse arr1: For each element num1, calculate the valid range:
    lower = num1 - d
    upper = num1 + d
4. Apply Binary Search. Use bisect_left(arr2, lower) to find the index of the first element greater than or equal to lower.
5. Check the result
    If idx == len(arr2), no element exists at or above the lower boundary.
    If arr2[idx] > upper, no element exists within the range.
    In either case, increment count.
6. Return count.

TC: O(mlogm+nlogm)
SC: O(m) 


------------------------------------------------------------------------------------------------------------------
Approach: Brute force

tc: O(n*m)
sc: O(1)

n=len of arr1
m=len of arr2

1. Initialize count = 0.
2. Traverse each element in arr1.
3. Initialize isValid = True.
4. Compare the current element with every element in arr2.
5. If abs(i - j) <= d:
   - Set isValid = False.
   - Break the inner loop.
6. If isValid is True, increment count.
7. Return count.

        count = 0

        for i in arr1:
            isValid = True
            for j in arr2:
                if abs(i - j) <= d:
                    isValid = False
                    break

            if isValid:
                count += 1

        return count




Input: arr1 = [4,5,8], arr2 = [10,9,1,8], d = 2


4-10=6 <=2? no
4-9=5 <=2? no
4-1=3 <=2? no
4-8=4 <=2? no
count=1

5-10=5<=2? no
5-9=4<=2? no
5-1=4<=2? no
5-8=3<=2? no
count=2

8-10=2<=2? yes
8-9=1<=2? yes
8-1=7<=2? no
8-8=0<=2> yes

return count=2

--------------------------------------------------------------------------------------------
Input: arr1 = [1,4,2,3], arr2 = [-4,-3,6,10,20,30], d = 3

1+4=5<=3? no
1+3=4<=3? no
1-6=5<=3? no
1-20=19<=3? no
1-30=29<=3? no
count=1

4+4=8<=3?no
4+3=7<=3?no
4-6=2<=3 yes 

2+4=6
2+3=5
2-6=4
2-10=7
2-20=18
2-30=28 so no
count=2

3+4=7
3+3=6
3-6=3<=3? yes

return count=2


"""

