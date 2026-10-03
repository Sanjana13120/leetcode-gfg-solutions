"""
Problem Link : https://practice.geeksforgeeks.org/problems/product-array-puzzle4525/1
Platform     : GFG
Difficulty   : Easy
"""

class Solution:
    def productExceptSelf(self, arr):
        # code here
        
        res=[1]*len(arr)
        left=1
        
        for i in range(len(arr)):
            res[i]=left
            left*=arr[i]
            
        right=1
        for i in range(len(arr)-1, -1, -1):
            res[i]*=right
            right*=arr[i]
        
        return res
            
        
        
'''

1 10 30 150 900

180 60 12 2 1

180 600 360 300 900


1 12
0  1
0 12
'''
