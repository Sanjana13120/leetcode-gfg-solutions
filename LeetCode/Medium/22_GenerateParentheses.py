"""
Problem Link : https://leetcode.com/problems/generate-parentheses/
Platform     : LeetCode
Difficulty   : Medium
"""

class Solution:
    def generateParenthesis(self, n: int) -> list[str]:

        res = []

        def backtrack(open, close, currstr):
            if open == close == n:
                res.append(currstr)
                return

            if open < n:
                backtrack(open + 1, close, currstr + "(")

            if close < open:
                backtrack(open, close + 1, currstr + ")")

        backtrack(0, 0, "")
        return res


"""
TC: O(n * C_n)
SC: O(n * C_n)  # including output
    O(n)        # auxiliary space


goal - generate all combinations of paranthesis for given n


n=3
((())) ()()() (())() ()(()) (()())

n=2

(()) ()()

approach: recursion/backtrack

base: open==closed==n 
        append to res

1. close<open: backtrack(open,close+1)
2. open<n: backtrack(open+1, close)


open=0 close=0 n=2

backtrack(0,0,"")
    open<n? 0<2? yes
    backtrack((,1,0)
        open<n?1<2?
        backtrack('((',2,0)
            open<n 2<2? no
            close<open? 0<2? yes
            backtrack('(()',2,1)
                open<n? 2<2? no
                close<open? 1<2? yes
                backtrack('(())',2,2) 
                    2==2===2? yes res= [(())]
                    return

        close<open? 0<1?
        backtrack('()',1,1)
            open<n? 1<2? yes
            backtrack('()(',2,1)
                open<n? 2<2? no
                close<open? 1<2?
                backtrack('()()'2,2)
                    2==2==2? yes  res= [(()), ()()]

            close<open? 1<1? no


 res= [(()), ()()]



"""

