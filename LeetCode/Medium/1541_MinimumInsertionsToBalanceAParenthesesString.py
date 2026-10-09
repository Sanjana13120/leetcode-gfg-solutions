"""
Problem Link : https://leetcode.com/problems/minimum-insertions-to-balance-a-parentheses-string/
Platform     : LeetCode
Difficulty   : Medium
"""

class Solution:
    def minInsertions(self, s: str) -> int:
        ans = 0
        open = 0
        i = 0

        while i < len(s):
            if s[i] == "(":
                open += 1

            else:
                if i + 1 < len(s) and s[i + 1] == ")":
                    i += 1
                else:
                    ans += 1

                if open > 0:
                    open -= 1
                else:
                    ans += 1
            i += 1

        return ans + (open * 2)


"""

tc: O(n)
sc: O(1)

goal - Return the minimum number of insertions needed to make s balanced.

conditions:
    1. ( has )) closing brackets.
    2. ( should be b4 ))

Input: s = "(()))"

0 1 2 3 4 
( ( ) ) ) 

so to make this s valid we need 1 )

( ()) )) - inner ( has )) okay but i=0 ( has only 1 ) so add more ) to make it balanced

open=0
ans=0

i=0 open = 1
i=1 open = 2
i=2 ) first check if we have another ) in i+1
    i=3 is ) so )) brackets 
    so open = 1 and skip i=3
    i=i+2

i=4 ) check if we have another ) in i+1
    i+1=5 out of index so ans=1 we need 1 ) to make s valid

    then dec open=0

return ans+open*2=1+0*2=1


--------------------------------------------------------------------------------------------------------
Input: s = "())"

ans=0 open=0

i=0 open=1
i=1 ) - check if i+1 also has ) 
    i=2 ) yes so open = 0 
    i=i+2 = 3

ans=0


--------------------------------------------------------------------------------------------------------
Input: s = "))())("

0 1 2 3 4 5
) ) ( ) ) (

ans=0 open=0

i=0 ) check if i+1 also )
    i=1 is ) but since open=0 we need one ( b4 )) so ans=1
    i=i+2=2

i=2 ( open =1
i=3 ) check if i+1 also )
    i=4 is ) and open>0 so dec open=0 
    skip i=4
    i=5

i=5 open = 1

return ans + open*2 = 1+1*2=3

"""

