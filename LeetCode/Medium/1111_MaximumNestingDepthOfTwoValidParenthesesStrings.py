"""
Problem Link : https://leetcode.com/problems/maximum-nesting-depth-of-two-valid-parentheses-strings/
Platform     : LeetCode
Difficulty   : Medium
"""

class Solution:
    def maxDepthAfterSplit(self, seq: str) -> list[int]:

        ans=[0]*len(seq)
        depth=0

        for i,ch in enumerate(seq):
            if ch=='(':
                depth+=1
                ans[i]=depth%2

            else:
                ans[i]=depth%2
                depth-=1

        return ans

'''
tc: O(n)
sc: O(n)

Goal:     Split the valid parentheses string into two valid parentheses strings such that the maximum nesting depth is minimized.

Approach:

Alternate between group 0 and group 1 at each nesting level.

depth 1 -> group 1
depth 2 -> group 0
depth 3 -> group 1
depth 4 -> group 0

depth % 2 gives exactly this alternating pattern

For '(':  First increase depth because this '(' creates a new nesting level. Then assign it using depth % 2.

For ')':  It closes the most recently opened '('.  Therefore, assign it using the current depth first.
          Then decrease depth.

Input: seq = "(()())"

0 1 2 3 4 5
( ( ) ( ) )
i

depth=0

i=0 -- depth=1 ans[0]=1
i=1 -- depth=2 ans[1]=0
i=2 -- ) so ans[2]=0 depth=1
i=3 -- depth=2 ans[3]=0
i=4 -- ) so ans[4]=0 depth=1
i=5 -- ) ans[5]=1 depth=0

ans=[1 0 0 0 0 1]

group 0 → () ()
group 1 → ()


Input: seq = "()(())()"

0 1 2 3 4 5 6 7
( ) ( ( ) ) ( )
              i 

depth = 0
ans= [1 1 1 0 0 1 1 1]

group 0 → ()
group 1 → () () ()

'''
