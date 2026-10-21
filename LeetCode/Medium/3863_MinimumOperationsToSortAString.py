"""
Problem Link : https://leetcode.com/problems/minimum-operations-to-sort-a-string/
Platform     : LeetCode
Difficulty   : Medium
"""

class Solution:
    def minOperations(self, s: str) -> int:
        n = len(s)

        if all(s[i] <= s[i + 1] for i in range(n - 1)):
            return 0

        if n == 2:
            return -1

        mn = min(s)
        mx = max(s)

        if s[0] == mn or s[-1] == mx:
            return 1

        for i in range(1, n - 1):
            if s[i] == mn or s[i] == mx:
                return 2

        return 3


"""
tc: O(n)
sc: O(1)

goal- Return the minimum number of operations required to make s sorted in non-descending order. If it is not possible, return -1.

approach:
1. If already sorted:
       return 0

2. If n == 2:
       return -1

3. Find:
       mn = min(s)
       mx = max(s)

4. If first character is mn  or last character is mx:
       return 1

5. If mn or mx appears in the middle  (indices 1 to n-2):
       return 2

6. Otherwise:
       return 3
        

Input: s = "dog"

sorting -- dgo but we cannot sort entire string

d o g

d is already sorted position

so take og becomes go
so dgo

s[i]<=s[i+1]
d<o yes
o<g no

min=d max=o
if s[0]==d or s[-1]==o? yes

return 1
-----------------------------------------------------------------------------------

Input: s = "card"

card becomes acrd

c>a? a<r? r>d? so false

min=a max=r

i=1
    a==a? or a==r? yes
        return 2

--------------------------------------------------------------------------------------

cba

cba--> cab--> acb--> abc
so 3 opr

c>b? b>a? 

min=a max=c

i=1
    b==a? or b==c? no

return 3





"""

