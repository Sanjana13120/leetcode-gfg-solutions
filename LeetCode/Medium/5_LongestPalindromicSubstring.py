"""
Problem Link : https://leetcode.com/problems/longest-palindromic-substring/
Platform     : LeetCode
Difficulty   : Medium
"""

class Solution:
    def longestPalindrome(self, s: str) -> str:
        def checkpalidrome(s, left, right):
            while left >= 0 and right < len(s) and s[left] == s[right]:
                left -= 1
                right += 1
            return s[left + 1 : right]

        largest = ""

        for i in range(len(s)):
            oddpalindrome = checkpalidrome(s, i, i)
            if len(largest) < len(oddpalindrome):
                largest = oddpalindrome

            evenpalidrome = checkpalidrome(s, i, i + 1)
            if len(largest) < len(evenpalidrome):
                largest = evenpalidrome

        return largest


"""
tc: O(n**2)
sc: O(n) including substring allocations
Auxiliary SC: O(1)

goal -  return the longest palindromic substring in s.

Approach:  Expand Around Center (Two Pointers)
Key Idea: A palindrome reads the same forward and backward. 
Every palindrome has two possible centers:

1. Odd-length palindrome:
   - Single character is the center.
   - Example: "bab"
   - Call: checkpalidrome(s, i, i)

2. Even-length palindrome:
   - Two adjacent characters form the center.
   - Example: "abba"
   - Call: checkpalidrome(s, i, i + 1)

1. Initialize largest = "".
2. Iterate through every index in the string.
3. Check both odd and even length palindromes.
4. Expand outward using two pointers (left and right).
5. Continue expanding while:
   - left >= 0
   - right < len(s)
   - s[left] == s[right]
6. Once expansion stops, return the valid palindrome using:
   s[left + 1:right]
7. Compare the palindrome length with largest.
8. Update largest if a longer palindrome is found.
9. Return largest.


------------------------------------------------------------------------------------------------------------------

Input: s = "babad"

0 1 2 3 4
b a b a d

largest = ""

i=0
odd = palidrome(s,0,0) = b
    largest= b
even = palidrome(s, 0,1)
left=0 right=1

i=1
odd=palindrome(s,1,1) = a
    left=1 right=1
    a==a? yes left=0 right=2
    b==b?yes left=-1 right=3
    return s[0:3] =bab
largest = bab

even = palidnrome(s,1,2) = ab
a!=b

i=2
odd= palidnrome(s,2,2) = b
    left=2 right=2 b==b? yes 
    left=1 right=3 a==a? yes
    left=0 right=4 b!=d
    return s[1:4] -->aba
largest=aba

even = palidrome(s,2,3) = ba
    b!=a

i=3
odd=palindrome(s,3,3) = a
    left=3 right=3 a==a? yes
    left=2 right=4 a!=d
    return s[3:4] -- a
largest= len(aba)> len(a) -- aba only

even =palindrome(s,3,4) --ad
    a!=d

i=4
odd=palindrome(s,4,4) = d
    left=4 right=4 d==d? yes
    left=3 right=5 


------------------------------------------------------------------------------------------------------------------
Input: s = "cbbd"

i=0


"""

