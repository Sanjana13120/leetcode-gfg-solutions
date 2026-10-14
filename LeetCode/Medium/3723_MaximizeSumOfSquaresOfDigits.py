"""
Problem Link : https://leetcode.com/problems/maximize-sum-of-squares-of-digits/
Platform     : LeetCode
Difficulty   : Medium
"""

class Solution:
    def maxSumOfSquares(self, num: int, sum: int) -> str:
        res = []

        if sum > num * 9:
            return ""

        for _ in range(num):
            digit = min(9,sum)
            res.append(str(digit))
            sum-=digit

        return "".join(res)


"""
tc: O(num)
sc: O(num)


goal - Return a string denoting the good integer n that achieves the maximum score. If there are multiple possible integers, return the maximum ​​​​​​​one. If no such integer exists, return an empty string.

conditions for int be good:
    1. The number of digits in n is exactly num.
    2. The sum of digits in n is exactly sum.

score =  sum of the squares of digits in n

Observation:

1. digits can be 0,1,2,...9
2. To maximize the score (sum of squares), make digits as large as possible.
Example:
    9 + 1  -> 81 + 1 = 82
    5 + 5  -> 25 + 25 = 50

Therefore, we should place the largest possible digit first.

Approach: Greedy
1. Check if a valid number can be formed.
       If sum > num * 9:
           return ""
   because even filling all digits with 9 cannot achieve the required digit sum.

2. Build the number greedily.
   For each digit position:
       - Place the largest possible digit.
       - A digit cannot exceed 9.
       - A digit cannot exceed the remaining sum.
       digit = min(9, remainingSum)
3. Reduce the remaining sum and continue forming the number.
4. If the remaining sum becomes 0 before all positions are used,   fill the remaining positions with 0.
5. Return the constructed number as a string.

Input: num = 2, sum = 3

so  we have 2 digit number so 10-99  and sum of digits = 3

2 digit num and sum of digit = 3 numbers are
12, 21, 30

now find the score
num=12 score=1+4=5
num=21 score=4+1=5
num=30 score=9+0=9

maxscore= 9

 num = 2, sum = 3

3>2*9=18? no
since sum=3<9 we can have max digit to 3
sum=3-3=0
num=1
res= [3]

sum==0 so append 0
res=[3,0]

return "30"
-------------------------------------------------------------------------------------------------------------

Input: num = 2, sum = 17

17>2*9=18?no

sum>=9? so we can place max digit 9 so res=[9]
sum=17-9=8
num=1

sum=8<9 so max digit 8 we can place so res=[9,8]

return "98"

-------------------------------------------------------------------------------------------------------------

Input: num = 1, sum = 10

10>9? yes return ""
we cannot have 1 digit to make sum=10

"""

