"""
Problem Link : https://leetcode.com/problems/remove-outermost-parentheses/
Platform     : LeetCode
Difficulty   : Easy
"""

class Solution:
    def removeOuterParentheses(self, s: str) -> str:

        res = []
        count = 0

        for ch in s:
            if ch == "(":
                if count > 0:
                    res.append(ch)
                count += 1

            else:
                count -= 1

                if count > 0:
                    res.append(ch)

        return "".join(res)


"""
tc: O(n)
sc: O(n)

goal - remove  outermost parentheses and return s

approach:

For '(': append only if we're already inside (count > 0), then increment.
For ')': decrement first, then append only if we're still inside (count > 0)

Input: s = "(()())(())"

0 1 2 3 4 5 6 7 8 9
( ( ) ( ) ) ( ( ) )

count = 0

i=0 count= 1
i=1 append count = 2
i=2 count=1 append
i=3 count=2 append
i=4 count=1 append
i=5 count=0 dont append
i=6 dont append since count=0  
    count=1

i=7 count=2 append
i=8 count=1 append
i=9 count=0 dont append

ans = () () ()



"""

