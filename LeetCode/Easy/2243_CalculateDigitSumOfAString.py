"""
Problem Link : https://leetcode.com/problems/calculate-digit-sum-of-a-string/
Platform     : LeetCode
Difficulty   : Easy
"""

class Solution:
    def digitSum(self, s: str, k: int) -> str:

        while len(s) > k:
            res = ""

            for i in range(0, len(s), k):
                group = s[i : i + k]

                total = sum(int(digit) for digit in group)
                res += str(total)

            s = res

        return s


"""
tc: O(n^2)
sc: O(n)

Approach: Simulation + String Manipulation

1. Repeat rounds while len(s) > k.
2. Divide the string into consecutive groups of size k.
3. Use slicing s[i:i+k] to extract each group.
4. Calculate the sum of digits in each group.
5. Convert the sum into a string and append it to res.
6. After processing all groups, update s = res.
7. Repeat until len(s) <= k.
8. Return s.


Input: s = "11111222223", k = 3

0 1 2 3 4 5 6 7 8 9 10
1 1 1 1 1 2 2 2 2 2 3

n=11
group = ""
i = 0,3,6,9  (0,11,3)
i=0 
    group=s[0:3]=sum(111)=3
    res=3
i=3
    group=s[3:6] =sum(112)=4
    res=34
i=6
    group=s[6:9] =sum(222)=6
    res=346
i=9 gtroup=s[9:11]=sum(23)=5
    res=3465

s=3465
len(s)>k? yes

i=0,3
i=0 group=s[0:3]=346=13 res=13
i=3 group=s[3:6]=5 res=135

s=135
len(s)>k? no return s=135



"""

