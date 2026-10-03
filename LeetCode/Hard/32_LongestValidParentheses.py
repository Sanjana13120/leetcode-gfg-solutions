"""
Problem Link : https://leetcode.com/problems/longest-valid-parentheses/
Platform     : LeetCode
Difficulty   : Hard
"""

class Solution:
    def longestValidParentheses(self, s: str) -> int:

        stack = [-1]
        maxlen = 0

        for i, ch in enumerate(s):
            if ch == "(":
                stack.append(i)

            else:
                stack.pop()

                if not stack:
                    stack.append(i)

                maxlen = max(maxlen, i - stack[-1])

        return maxlen


"""
tc: O(n)
sc: O(n)

goal - return the length of the longest valid (well-formed) parentheses substring.

(()
() - this is the formed paranthesis so length is 2

Input: s = ")()())"

() () - this is the formed paranthesis so length is 4

approach - stack

1. Initialize stack = [-1], using -1 as a boundary before the string.
2. If ch == '(':  Push its index onto the stack.
3. If ch == ')':
   - Pop the stack.
   - If the stack becomes empty:
       - This ')' has no matching '('.
       - Use its index as the new boundary.
   - Otherwise:
       - The top of the stack is the boundary of the current valid substring.
       - Calculate the current length and update maxlen.

4. The stack's top index tells us where the current valid region starts  (more precisely, the boundary just before it).


Input: s = "(()"

stack =[-1]

i=0 ( stack =[-1,0]
i=1 ( stack =[-1,0,1]
i=2 ) stack.pop() -- stack=[-1,0]
    maxlen=2-0=2

----------------------------------------------------------------------------------------------

s=()

stack = [-1]

i=0 stack=[-1,0]
i=1 stack = [-1]
    maxlen=1+1=2

----------------------------------------------------------------------------------------------

0 1 2 3 4 5
) ( ) ( ) )
          i

stack = [-1]
maxlen = 0

i=0  stack=[0]
i=1 stack=[0,1]
i=2 stack =[0]
    maxlen=2-0=2
i=3 stack=[0,3]
i=4 stack = [0]
    maxlen=max(2, 4-0)=4
i=5 stack=[5]

----------------------------------------------------------------------------------------------

s = "()(())"

0 1 2 3 4 5
( ) ( ( ) )

stack = [-1]
maxlen=0

i=0 stack=[-1,0]
i=1 stack=[-1]
    maxlen=max(0,1+1)=2
i=2 stack=[-1,2]
i=3 stack=[-1,2,3]
i=4 stack=[-1,2]
    maxlen=max(2,4-2)=2
i=5 stack=[-1]
    maxlen=max(2,5+1)=6


"""

