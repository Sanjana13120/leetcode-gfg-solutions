"""
Problem Link : https://leetcode.com/problems/find-the-distance-value-between-two-arrays/
Platform     : LeetCode
Difficulty   : Easy
"""

class Solution:
    def findTheDistanceValue(self, arr1: list[int], arr2: list[int], d: int) -> int:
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


"""
tc: O(n*m)
sc: O(1)

n=len of arr1
m=len of arr2

goal- return the distance value between the two arrays.

Distance condition:
For every arr1[i], there should NOT exist any arr2[j] such that abs(arr1[i] - arr2[j]) <= 

Approach: Brute force

1. Initialize count = 0.
2. Traverse each element in arr1.
3. Initialize isValid = True.
4. Compare the current element with every element in arr2.
5. If abs(i - j) <= d:
   - Set isValid = False.
   - Break the inner loop.
6. If isValid is True, increment count.
7. Return count.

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

