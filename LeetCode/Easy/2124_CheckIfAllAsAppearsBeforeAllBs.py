"""
Problem Link : https://leetcode.com/problems/check-if-all-as-appears-before-all-bs/
Platform     : LeetCode
Difficulty   : Easy
"""

class Solution:
    def checkString(self, s: str) -> bool:
        return 'ba' not in s



'''
tc: O(n)
sc: O(1)

goal -  return true if every 'a' appears before every 'b' in the string. Otherwise, return false.

it should not be ba 
'''
