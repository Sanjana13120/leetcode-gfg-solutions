"""
Problem Link : https://practice.geeksforgeeks.org/problems/kadanes-algorithm-1587115620/1
Platform     : GFG
Difficulty   : Medium
"""

class Solution:
    def maxSubarraySum(self, arr):
        # Code here
        currsum=maxsum=arr[0]
        for i in range(1, len(arr)):
            currsum=max(currsum+arr[i],arr[i])
            maxsum=max(currsum,maxsum)
            
        return maxsum


'''

5 4 -1 7 8 op=23
         i

currsum = 23
maxsum  = 23

'''
