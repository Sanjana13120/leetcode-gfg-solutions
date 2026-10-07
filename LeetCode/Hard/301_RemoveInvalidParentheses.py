"""
Problem Link : https://leetcode.com/problems/remove-invalid-parentheses/
Platform     : LeetCode
Difficulty   : Hard
"""

class Solution:
    def removeInvalidParentheses(self, s: str) -> list[str]:
        res = set()

        # Count extra ')' and '(' that must be removed
        open = close = 0

        for ch in s:
            if ch == "(":
                open += 1
            elif ch == ")":
                if open > 0:
                    open -= 1
                else:
                    close += 1

        def dfs(index, left, right, balance, path):
            if index == len(s):
                if balance == 0 and left == 0 and right == 0:
                    res.add("".join(path))
                return

            ch = s[index]

            # Remove current character
            if ch == "(" and left > 0:
                dfs(index + 1, left - 1, right, balance, path)

            elif ch == ")" and right > 0:
                dfs(index + 1, left, right - 1, balance, path)

            # Keep current character
            if ch == "(":
                path.append(ch)
                dfs(index + 1, left, right, balance + 1, path)
                path.pop()

            elif ch == ")":
                # Can't allow balance to become negative
                if balance > 0:
                    path.append(ch)
                    dfs(index + 1, left, right, balance - 1, path)
                    path.pop()

            else:
                path.append(ch)
                dfs(index + 1, left, right, balance, path)
                path.pop()

        dfs(0, open, close, 0, [])

        return list(res)

