"""
Problem Link : https://leetcode.com/problems/stone-removal-game/
Platform     : LeetCode
Difficulty   : Easy
"""

class Solution:
    def canAliceWin(self, n: int) -> bool:
        remove = 10
        Alice = True

        while n >= remove:
            n -= remove
            remove -= 1
            Alice = not Alice

        return not Alice



"""
tc: O(n)
sc: O(1)

goal -  return true if Alice wins the game and false otherwise.

Approach: Simulation

1. Alice starts by removing 10 stones.
2. Each subsequent player removes 1 fewer stone than the previous player.
3. Use a variable `remove` to track the required stones.
4. Use a boolean `Alice` to track whose turn it is.
5. Continue while enough stones are available.
6. After each valid move:
   - Subtract `remove` from n.
   - Decrease `remove` by 1.
   - Switch turns.
7. When the loop ends, the current player cannot move.
8. Return `not Alice` because Alice wins if Bob cannot move.

Input: n = 12

Alice - 10
remaining - 2 but bob has to remove 9 stones

so Alice wins

n=50

A - 10 R - 40
B - 9  R - 31
A - 8  R - 23
B - 7  R - 16
A - 6  R - 10
B - 5  R - 5
A - 4  R - 1
B - 3  R - 1-3=-2 X
"""

