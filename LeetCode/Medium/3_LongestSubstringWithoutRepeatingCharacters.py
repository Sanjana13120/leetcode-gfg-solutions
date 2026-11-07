"""
Problem Link : https://leetcode.com/problems/longest-substring-without-repeating-characters/
Platform     : LeetCode
Difficulty   : Medium
"""

class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        seen = set()
        maxlen = 0

        for right in range(len(s)):

            while s[right] in seen:
                seen.remove(s[left])
                left += 1

            seen.add(s[right])

            maxlen = max(maxlen, right - left + 1)

        return maxlen


"""
tc: O(n)
sc: O(n)

goal - find the length of the longest substring without duplicate characters.

Approach: sliding window + set

Key Idea:
Use two pointers (left and right) to maintain a sliding window. Use a set to keep track of unique characters in the current window.

If a duplicate character is found:
1. Remove characters from the set starting from the left.
2. Move the left pointer forward.
3. Continue until the duplicate is removed.

Once there are no duplicates:
1. Add the current character to the set.
2. Calculate the current window length.
3. Update maxlen if the current window is larger.

Window length formula:
right - left + 1

Input: s = "abcabcbb"
seen = {}
0 1 2 3 4 5 6 7
a b c a b c b b
              r
              l

right = 7
left = 7
maxlen = 3
seen = {b}

return maxlen = 3

----------------------------------------------------------------------------------------------------

Input: s = "pwwkew"

0 1 2 3 4 5
p w w k e w
          r
      l

right = 5
left = 3
maxlen = 3
seen = {k,e,w}

return 3


"""

