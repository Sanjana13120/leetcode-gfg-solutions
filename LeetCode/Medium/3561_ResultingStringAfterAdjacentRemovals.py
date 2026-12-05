"""
Problem Link : https://leetcode.com/problems/resulting-string-after-adjacent-removals/
Platform     : LeetCode
Difficulty   : Medium
"""

class Solution:
    def resultingString(self, s: str) -> str:
        stack = []

        for ch in s:
            if stack:
                diff = abs(ord(stack[-1]) - ord(ch))

                if diff == 1 or diff == 25:
                    stack.pop()
                    continue

            stack.append(ch)

        return "".join(stack)


"""
tc: O(n)
sc: O(n)

goal -Return the resulting string after no more operations can be performed.

- Remove the leftmost pair of adjacent characters in the string that are consecutive in the alphabet, in either order (e.g., 'a' and 'b', or 'b' and 'a').
- Shift the remaining characters to the left to fill the gap.
 'a' and 'z' are consecutive.


Approach: Stack

1. Initialize an empty stack to maintain the resulting string.
2. Traverse the input string from left to right.
3. For each character:
   - Check if the stack is not empty.
   - Compare the current character with the top of the stack.
   - Calculate the absolute difference between their ASCII values.
4. If the difference is 1 or 25:
   - The characters are consecutive in the alphabet.
   - Difference 25 handles the circular case ('a' and 'z').
   - Remove the top character from the stack.
   - Skip adding the current character.
5. Otherwise, push the current character onto the stack.
6. Return the remaining characters by joining the stack.

Why Stack?
Removing a pair can create a new adjacent pair. The stack automatically handles this because each new character is compared with the last remaining character.

-----------------------------------------------------------------------------------------------------------------
Input: s = "abc"

stack = []

ch = a stack = [a]
ch = b 98-97=1 so pop stack = []
ch = c stack = [c]

return c

-----------------------------------------------------------------------------------------------------------------
Input: s = "adcb"

ch = a stack = [a]
ch = d 100-97=4 stack = [a,d]
ch = c 100-99=1 stack = [a]
ch = b 98-97=1 stack = []

return ""

------------------------------------------------------------------------------------------------------------------
Input: s = "zadb"

ch = z stack = [z]
ch = a 122-97=25 stack = []
ch = d stack = [d]
ch = b 100-97=3 stack = [db]

return db
"""

