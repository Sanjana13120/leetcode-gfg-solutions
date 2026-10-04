"""
Problem Link : https://leetcode.com/problems/valid-parenthesis-string/
Platform     : LeetCode
Difficulty   : Medium
"""

class Solution:
    def checkValidString(self, s: str) -> bool:

        low = 0
        high = 0

        for ch in s:
            if ch == "(":
                low += 1
                high += 1

            elif ch == ")":
                low -= 1
                high -= 1

            elif ch == "*":
                low -= 1
                high += 1

            if low < 0:
                low = 0
            if high < 0:
                return False

        return low == 0


"""
tc: O(n)
sc: O(1)
Goal:   Return true if s can be made into a valid parentheses string.

Rules:
    1. Every '(' must eventually have a matching ')'.
    2. Every ')' must have a matching '('.
    3. '*' can represent '(', ')' or ''.

Approach: Greedy

Instead of checking every possible interpretation of '*', keep a RANGE of possible unmatched '('.

low  = minimum possible number of unmatched '('
high = maximum possible number of unmatched '('

If high < 0:     No possible interpretation remains -> false

At the end: low == 0   -> there is at least one valid interpretation -> true

Input: s = "(*))"

( * ) )
    i

min=0 max=0

i=0 --> ( min=1 max=1
i=1 --> * can be ( then 1+1=2 
          can be ) 1-1=0
          can be "" 1
        min=0 max=2

i=2 -->  ) min=0-1=-1 cannot be neg so min=0
           max=2-1=1

i=3 --> ) min=0-1=-1 cannot be neg so min=0
          max=1-1=0

min = the smallest possible number of unmatched ( after interpreting the characters seen so far

so return min==0 --> true

-------------------------------------------------------------------------------------------------------
s= ()

i=0 ( min=1 max=1
i=1 ) min=0 max=0 

return min==0 -->True

-------------------------------------------------------------------------------------------------------
s= )*(
min=0 max=0

i=0  ) min=-1 max=-1
        min=0 max=-1 return False

-------------------------------------------------------------------------------------------------------

s = "(((***"
min=0 max=0

i=0 ( min=1 max=1
i=1 ( min=2 max=2
i=2 ( min=3 max=3
i=3 * min=2 max=4
i=4 * min=1 max=5
i=5 * min=0 max=6

return min==0--> true ((()))


"""

