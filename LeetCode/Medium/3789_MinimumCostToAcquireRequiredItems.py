"""
Problem Link : https://leetcode.com/problems/minimum-cost-to-acquire-required-items/
Platform     : LeetCode
Difficulty   : Medium
"""

class Solution:
    def minimumCost(
        self, cost1: int, cost2: int, costBoth: int, need1: int, need2: int
    ) -> int:
        # Option 1: Buy all items individually
        option1 = cost1 * need1 + cost2 * need2

        # Option 2: Buy only combined items.
        option2 = max(need1, need2) * costBoth

        # Option 3: Buy combined items for the common requirement and individual items for the remaining requirements.
        common = min(need1, need2)
        option3 = (
            common * costBoth + (need1 - common) * cost1 + (need2 - common) * cost2
        )

        return min(option1, option2, option3)


"""
tc: O(1)
sc: O(1)

goal- Return an integer representing the minimum possible total cost to achieve these requirements.
total contribution toward type 1 is at least need1 and the total contribution toward type 2 is at least need2.

Available purchases:
1. Type 1: cost1 -> gives 1 unit of type 1.
2. Type 2: cost2 -> gives 1 unit of type 2.
3. Both: costBoth -> gives 1 unit of each type.

Approach: Greedy
We have three possible strategies:
1. Buy only individual items:
    option1 = cost1*need1 + cost2*need2

2. Buy only combined items.  
    option2 = max(need1,need2) * costBoth
max? coz Each combined item provides one unit of both types. We must satisfy the larger requirement.

3. Buy some combined items and some individual items. 
    common = min(need1, need2)
Buy 'common' combined items to satisfy the smaller requirement.Buy the remaining units individually.
    option3 = common * costBoth + (need1 - common) * cost1 + (need2 - common) * cost2

4. finally return min(option1, option2, option3)
-------------------------------------------------------------------------------------------------------------
Input: cost1 = 3, cost2 = 2, costBoth = 1, need1 = 3, need2 = 2

3*3 + 2*2 = 13
buy 3 combined - 3*1=3
2*1 + (1*3) = 5

so min is 3

-------------------------------------------------------------------------------------------------------------
Input: cost1 = 5, cost2 = 4, costBoth = 15, need1 = 2, need2 = 3

5*2+4*3=22
3*15 = 45
2*15 + (1*4) = 34

so min is 22

Input: cost1 = 5, cost2 = 4, costBoth = 15, need1 = 0, need2 = 0

5*0+4*0=0
0*15=0
0+0=0

return 0

"""

