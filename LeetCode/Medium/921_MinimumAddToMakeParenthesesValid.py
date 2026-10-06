"""
Problem Link : https://leetcode.com/problems/minimum-add-to-make-parentheses-valid/
Platform     : LeetCode
Difficulty   : Medium
"""

class Solution:
    def minAddToMakeValid(self, s: str) -> int:
        open = 0
        close = 0

        for ch in s:
            if ch == "(":
                open += 1
            else:
                if open > 0:
                    open -= 1
                else:
                    close += 1

        return open + close


"""
tc: O(n)
sc: O(1)

goal - Return the minimum number of moves required to make s valid.

conditions:
1. empty string
2. AB --> ()()
3. (A) --> (())

approach: Greedy / Counting

Track:
- open = unmatched ()
- close = unmacthed )


Input: s = "())"

() - 1 pair

to make ) another pair we need 1 open bracket --> ()
so 1

open=0 close=0

( -open =1
) - open>0 --> open-=1 so open=0
) open==0 so close+=1 so close=1

return open+close=0+1=1

Input: s = "((("
we need ))) 3 close bracket to make valid paranthesis

( - open=1
( - open=2
( - open=3

return open+close=3+0=3

Input: s = "()("

open=1
open=0
open=1

return 1+0=1


"""

