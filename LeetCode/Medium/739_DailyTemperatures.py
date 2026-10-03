"""
Problem Link : https://leetcode.com/problems/daily-temperatures/
Platform     : LeetCode
Difficulty   : Medium
"""

class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        stack = []
        res = [0] * len(temperatures)

        for i in range(len(temperatures)):
            while stack and temperatures[i] > stack[-1][0]:
                temperature, index = stack.pop()

                res[index] = i - index

            stack.append((temperatures[i], i))

        return res


"""
tc: O(n)
sc: O(n)

goal - find the no of days until the next warm temparature

Approach: Monotonic Stack

1. Initialize res = [0] * n  and stack = [] storing (temperature, index).
We store the index because when a warmer temperature arrives, we need to know how many positions/days apart the two temperatures are.
2. For each temperature:
   - While current temperature > temperature at stack top:
       - Pop (temp, idx)
       - res[idx] = current_index - idx
3. Push (current_temp, current_index) onto the stack.
4. Elements remaining in the stack have no warmer day, so their result remains 0.


Input: temperatures = [73,74,75,71,69,72,76,73]

73 74 75 71 69 72 76 73
i

stack = []
res= [0 0 0 0 0 0 0 0]

i=0 stack=[(73,0)]
i=1 74>73? yes stack = []
    res[0] = 1-0=1
    stack = [(74,1)]
i=2 75>74? yes stack = []
    res[1] = 2-1=1
    stack = [(75,2)]

i=3 71>75?no  stack = [(75,2),(71,3)]
i=4 69>71? no 
    stack = [(75,2),(71,3),(69,4)]
i=5 72>69  yes  stack = [(75,2),(71,3)]
    res[4]=5-4=1
    72>71? yes stack = [(75,2)]
    res[3]=5-3=2
    72>75? no 
    stack = [(75,2), (72,5)]

i=6 76>72? yes stack = [(75,2)]
    res[5]=6-5=1
    76>75? yes stack = []
    res[2]=6-2=4
    stack =[(76,6)]

i=7 73>76?no

res= [1 1 4 2 1 1 0 0]


"""

