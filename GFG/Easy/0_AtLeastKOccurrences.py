"""
Problem Link : https://practice.geeksforgeeks.org/problems/first-element-to-occur-k-times5150/1
Platform     : GFG
Difficulty   : Easy
"""

class Solution:
    def firstElementKTime(self, arr: list[int], k: int) -> int:
        # code here
        freq = {}

        for num in arr:

            freq[num] = freq.get(num, 0) + 1

            if freq[num] == k:
                return num

        return - 1

'''
tc: O(n)
sc: O(n)

goal - find the first element that occurs at least k times in the array.

conditions:
    1. if multiple ele satisfy then return ele whose k - th occurrence appears earliest in the arr
    2. else - 1
    
Approach: Single-pass HashMap (Frequency Counter)

1. Initialize an empty frequency dictionary.
2. Traverse the array from left to right.
3. Increment the frequency of the current element.
4. Check if its frequency has reached k.
5. If freq[num] == k, immediately return num.
6. If traversal finishes without finding an element, return -1.

---------------------------------------------------------------------------------------------------
Input: arr[] = [1, 7, 4, 3, 4, 8, 7], k = 2

num=1 freq = {1:1}
num=2 freq = {1:1 7:1}
num=4 freq = {1:1 7:1, 4:1}
num=3 freq = {1:1 7:1, 4:1 3:1}
num=4 freq = {1:1 7:1, 4:2 3:1}
    freq[4]=2==2? yes return 4
    
---------------------------------------------------------------------------------------------------
Input: arr[] = [3, 1, 3, 4, 5, 1, 3, 3, 5, 4], k = 3

num=3 freq={3:1}
num=1 freq={3:1, 1:1}
num=3 freq={3:2, 1:1}
num=4 freq={3:2, 1:1 4:1}
num=5 freq={3:2, 1:1 4:1 5:1}
num=1 freq={3:2, 1:2 4:1 5:1}
num=3 freq={3:3, 1:2 4:1 5:1}
    freq[3]=3==3? yes return 3

---------------------------------------------------------------------------------------------------
Input: arr[] = [10, 8, 2], k = 10

num=10 freq={10:1}
num=8 freq={10:1 8:1}
num=2 freq={10:1 8:1 2:1}

return -1


'''

