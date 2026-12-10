"""
Problem Link : https://practice.geeksforgeeks.org/problems/search-in-a-matrix17201720/1
Platform     : GFG
Difficulty   : Unknown
"""

class Solution:
	def matSearch(self, mat, x):
		# code here
		rows = len(mat)
		cols = len(mat[0])
		
		r = 0
		c = cols - 1
		
		while r < rows and c >= 0:
		    if mat[r][c] == x:
		        return True
		        
		    elif mat[r][c] < x:
		        r += 1
		    
		    else:
		        c -= 1
		        
		return False
		    
		
		
'''
tc: O(r+c)
sc: O(1)

goal -  return true if the element x is present in the matrix else false

Approach: Staircase Search (Top-Right Corner Approach).

since all row and col is sorted in inc order 



Input: mat[][] = [[3, 30, 38], [20, 52, 54], [35, 60, 69]], x = 62
  
   0  1  2
0 03 30 38
1 20 52 54
2 35 60 69


rows = 3 cols = 3

r = 0 c = 2 ->  38<62 so r+=1
    
r = 1 c = 2 ->  54<62 so r+=1
    
r = 2 c = 2 ->  69>62 c-=1

r = 2 c = 1 ->  60<62 r+=1

r = 3 c = 1 X return False

------------------------------------------------------------------------------------------

Input: mat[][] = [[18, 21, 27],  [38, 55, 67]], x = 55
    
   0  1  2
0 18 21 27
1 38 55 67

row = 2 cols = 3

r = 0 c = 2 ->  27<55 r+=1
r = 1 c = 2 ->  67>55 c-=1
r = 1 c = 1 ->  55==55 return True


'''
