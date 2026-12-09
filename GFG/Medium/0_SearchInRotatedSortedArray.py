"""
Problem Link : https://practice.geeksforgeeks.org/problems/search-in-a-rotated-array4618/1
Platform     : GFG
Difficulty   : Medium
"""

class Solution:
    def search(self, arr, key):
        # code here
        start = 0
        end = len(arr) - 1
        
        while start <= end:
            mid = start + (end - start) // 2
            
            if arr[mid] == key:
                return mid
                
            elif arr[start] <= arr[mid]:
                if arr[start] <= key < arr[mid]:
                    end = mid - 1
                else:
                    start = mid + 1
                
            else:
                if arr[mid] < key <= arr[end]:
                    start = mid + 1
                else:
                    end = mid - 1
                    
        return -1
            
        
        
        
'''
tc: O(logn)
sc: O(1)

goal - find the index of a target key.  If the key is not present in the array, return -1.

initally sorted then rotated
approach: binary search

Input: arr[] = [5, 6, 7, 8, 9, 10, 1, 2, 3], key = 3

0 1 2 3 4  5 6 7 8
5 6 7 8 9 10 1 2 3
               sm e

start = 0  end = 8 mid = 4
    9==3? no
    5<9? yes
        5<=3<9? no so start=mid+1=5
        
start = 5  end=8  mid=6
    1==3?no
    10<1?no
    1<3<=3? yes start=mid+1=7
    
start=7 end=8 mid=7
    2==3?ni
    2<=2? yes 
        2<=3<3?no start=mid+1=8
        
start=8 end=8 mid=8
    3==3?yes return 3
---------------------------------------------------------------------------------------------
Input: arr[] = [3, 5, 1, 2], key = 6

0 1 2 3
3 5 1 2
    s e

start=0 end=3 mid=1
    3<=5? yes
        3<=6<5?no start=2

start=2 end=3 mid=2
    1<=1? yes
        1<=6<2 no start=3
        
start=3 end=3 mid=3
    2==6? no
    2<=2? yes
        2<=6<2?no start=4
        
return -1

---------------------------------------------------------------------------------------------
Input: arr[] = [33, 42, 72, 99], key = 42

start=0 end=3 mid=1
    42==42? yes return 1


'''
