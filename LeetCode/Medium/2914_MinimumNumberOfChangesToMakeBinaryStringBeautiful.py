"""
Problem Link : https://leetcode.com/problems/minimum-number-of-changes-to-make-binary-string-beautiful/
Platform     : LeetCode
Difficulty   : Medium
"""

class Solution:
    def minChanges(self, s: str) -> int:
        count = 0

        for i in range(0, len(s), 2):
            if s[i] != s[i + 1]:
                count += 1

        return count


"""
tc: O(n)
sc: O(1)

goal -  Return the minimum number of changes required to make the string s beautiful.
beautiful means
    1. substring has even length
    2. each contains only 1s or 0s

Approach:

Input: s = "1001"

0 1 2 3
1 0 0 1

i=0 1!=0? count=1
i=2 0!=1? count=2

-------------------------------------------------------------------------------------------------------------------
Input: s = "10"

i=0 1!=0? count=1
-------------------------------------------------------------------------------------------------------------------
Input: s = "0000"

i=0 0==0? count=0
i=2 0==0? count=0

return count=0
-------------------------------------------------------------------------------------------------------------------
s = "110100"

i=0 1==1? yes count=0
i=2 0!=1 count=1
i=4 0==0 count=1

return count=1


"""

