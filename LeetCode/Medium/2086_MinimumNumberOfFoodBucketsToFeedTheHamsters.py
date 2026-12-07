"""
Problem Link : https://leetcode.com/problems/minimum-number-of-food-buckets-to-feed-the-hamsters/
Platform     : LeetCode
Difficulty   : Medium
"""

class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        hamsters = list(hamsters)
        bucket = 0

        for i in range(n):
            if hamsters[i] != "H":
                continue

            # Already fed by left bucket
            if i > 0 and hamsters[i - 1] == "B":
                continue

            # Prefer right side
            elif i + 1 < n and hamsters[i + 1] == ".":
                hamsters[i + 1] = "B"
                bucket += 1

            elif i > 0 and hamsters[i - 1] == ".":
                hamsters[i - 1] ="B"
                bucket += 1

            # Otherwise try left side
            else:
                return -1

        return bucket


"""
tc: O(n)
sc: O(n)

goal - Return the minimum number of food buckets you should place at empty indices to feed all the hamsters or -1 if it is impossible to feed all of them.

Approach: Greedy


Input: hamsters = "H..H"

0 1 2 3
H . . H

n=4 
bucket=0

i=0 -> H 
    left is B? no
    right = i=1 '.' can be placed so hamsters[1]=B
    bucket =1--> HB.H

i=1 -> B skip

i=2 -> . skip

i=3 -> H 
    left is B? no
    right = i+1 = 4 NP
    left = i-1=2 is . so we can place so hamesters[2]=B
    bucket = 2 --> HBBH
    

return bucket=2

------------------------------------------------------------------------------------------------------------------
Input: hamsters = ".H.H."

n=5
bucket= 0

i=0 -> . skip
i=1 -> H check right and left
    right = 2 -> . can be placed so hamster[2]=B
    bucket=1 -> .HBH.

i=2 -> B skip

i=3 -> H   
    check left=2 B so skip

i=4 -> . skip

return 1
------------------------------------------------------------------------------------------------------------------
Input: hamsters = ".HHH."

n=5
bucket=0

i=0 -> . skip

i=1 -> H
    left is B?no
    right = 2 -> H X
    left = 0 is . so place hamster[0]=B
    bucket = 1 so BHHH.

i=2 -> H
    left is B?no
    right=1 is H X
    left=1 is H X
    else return -1
"""

