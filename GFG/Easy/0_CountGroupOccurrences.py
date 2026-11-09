"""
Problem Link : https://practice.geeksforgeeks.org/problems/count-the-characters1821/1
Platform     : GFG
Difficulty   : Easy
"""

from collections import defaultdict

class Solution:
    def getCount (self, s, k):
        # code here
        freq = defaultdict(int)
        i = 0

        while i<len(s):
            ch = s[i]
            freq[ch] += 1

            while i<len(s) and ch == s[i]:
                i += 1

        count = 0

        for ch in freq:
            if freq[ch] == k:
                count += 1

        return count

'''
tc: O(n)
sc: O(d)

d - number of distinct characters.

goal - count the number of distinct characters that appear in exactly k groups in the string.

Input: s = "abc", k = 1

a | b | c

freq = {a: 1 b: 1 c: 1}

count = 3
-------------------------------------------------------------------------------------------------------
Input: s = "geeksforgeeks", k = 2

g | ee | k | s | f | o | r | g | ee | k | s
freq = {'g': 2, 'e': 2, 'k': 2, 's': 2, 'f': 1, 'o': 1, 'r': 1}

g,e,k,s ==2

count=4

-------------------------------------------------------------------------------------------------------
Input: s = "aaaaa", k = 2

|aaaaa|

freq = {a:1}

1!=2 return 0

'''

