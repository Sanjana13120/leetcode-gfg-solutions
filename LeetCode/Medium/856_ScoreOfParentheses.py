"""
Problem Link : https://leetcode.com/problems/score-of-parentheses/
Platform     : LeetCode
Difficulty   : Medium
"""

class Solution:
    def scoreOfParentheses(self, s: str) -> int:

        stack = [0]

        for ch in s:
            if ch == "(":
                stack.append(0)

            else:
                inside = stack.pop()

                if inside == 0:
                    score = 1

                else:
                    score = 2 * inside

                stack[-1] += score

        return stack[-1]


"""
tc: O(n)
sc: O(n)

goal -  return the score of the string.

condition:
    1. () - means 1 score
    2. AB - A+B means ()()
    3. (A) - 2*A --> (())

approach - stack


Input: s = "()"

stack = [0]
i=0 ( stack = [0 0]
i=1 ) pop and stack = [1]

return stack[-1]

------------------------------------------------------------------------------------------------------------

Input: s = "(())"

stack = [0]

i=0 ( stack = [0 0]
i=1 ( stack = [0 0 0]
i=2 ) so pop the top stack = [0 0]
        and stack[1]+=1 stack = [0 1]

i=3 ) stack[-1]=1 so it represents A pop it 
        2*A=2*1=2
        stack = [2]

return stack[-1]

------------------------------------------------------------------------------------------------------------
Input: s = "()()"

stack = [0]

stack = [0]
i=0 ( stack = [0 0]
i=1 ) pop and stack = [1]
i=2 ( stack = [1 0]
i=3 ) so pop stack = [2]

"""

