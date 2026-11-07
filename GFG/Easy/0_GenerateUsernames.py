"""
Problem Link : https://practice.geeksforgeeks.org/problems/new-registration-system--150419/1
Platform     : GFG
Difficulty   : Easy
"""

class Solution:
    def generateUsernames(self, arr: list[str]) -> list[str]:
        reserved = set(arr)
        count = {}
        res = []

        for s in arr:
            if s not in count:
                count[s] = 1
                res.append(s)
            else:
                i = count[s]

                while s + str(i) in reserved:
                    i += 1

                reserved.add(s + str(i))
                count[s] = i + 1
                res.append(s + str(i))

        return res

'''
tc: O(n+k)
sc: O(n)

n = Number of usernames 
K = Total number of suffix candidates checked across all executions of the while loop.

goal - Return the array of generated usernames.

Input: arr[] = ["a", "a", "a1", "a"]

reserved = {a, a1}
result = []
count = {}

s = a not in count
    count = {a: 1}
    res = [a]

s = a in count? yes
    i = 1
    check if a + 1 = a1 in reserved? yes i = 2
    now add a2 to reserverd = {a, a1, a2}
    count = {a: 2}
    res = [a, a2]

s = a1 in count? no
    count = {a: 2, a1:1}
    res = [a, a2, a1]

s = a in count? yes
    i = 2
    a2 in reserved? yes i = 3
    reserverd = {a, a1, a2, a3}
    count = {a: 3, a1:1}
    res = [a, a2, a1, a3]

return res = [a, a2, a1, a3]

'''

