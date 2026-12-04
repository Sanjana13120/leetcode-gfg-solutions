"""
Problem Link : https://leetcode.com/problems/first-matching-character-from-both-ends/
Platform     : LeetCode
Difficulty   : Easy
"""

class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        n = len(s)

        for i in range(n):
            if s[i] == s[n - i - 1]:
                return i

        return -1


"""
tc: O(n)
sc: O(1)

goal - Return the smallest index i such that s[i] == s[n - i - 1].

Input: s = "abcacbd"

0 1 2 3 4 5 6
a b c a c b d

n=7

s[0] == s[5]? a==b?no
s[1] == s[5]? b==b?yes ans=1
s[2] == s[4]? c==c? yes ans=min(1,2)=1
s[3] == s[3]? a==a? yes ans=1
s[4] == s[2]? c==c? yes ans=1
s[5] == s[1]? b==b? yes ans=1
s[6] == s[0]? d==a? no

return ans=1


Input: s = "abc"

0 1 2
a b c

n=3

s[0]==s[2]? a==c?no
s[1]==s[1]? b==b? yes ans=1
"""

