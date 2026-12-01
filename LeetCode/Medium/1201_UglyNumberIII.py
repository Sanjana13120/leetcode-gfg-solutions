"""
Problem Link : https://leetcode.com/problems/ugly-number-iii/
Platform     : LeetCode
Difficulty   : Medium
"""

from math import lcm

class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        ab = lcm(a, b)
        bc = lcm(b, c)
        ca = lcm(c, a)
        abc = lcm(ab, c)

        start = 1
        end = n * min(a, b, c)

        while start < end:
            mid = start + (end - start) // 2

            if (
                mid // a
                + mid // b
                + mid // c
                - mid // ab
                - mid // bc
                - mid // ca
                + mid // abc
                < n
            ):
                start = mid + 1
            else:
                end = mid

        return start


"""
tc: O(log(n.min(a,b,c))
sc: O(1)
goal -  return the nth ugly number.

Approach: Binary Search on Answer + Inclusion-Exclusion

1. Search Space:
   - start = 1
   - end = n * min(a, b, c)
   - Upper bound is guaranteed because the first n multiples of the smallest divisor are all ugly numbers.

2. Counting Ugly Numbers:
Use Inclusion-Exclusion Principle to count numbers <= mid divisible by at least one of a, b, or c.

   - Add individual multiples.
   - Subtract pairwise overlaps using LCM.
   - Add back the triple overlap.

3. Binary Search:
   - If count(mid) < n:
       Not enough ugly numbers, search right.
       start = mid + 1

   - Otherwise:
       We have at least n ugly numbers.
       Search left for a smaller valid answer.
       end = mid

   Find the smallest number where count(mid) >= n.


Key Pattern:
Binary Search on Answer + Inclusion-Exclusion

----------------------------------------------------------------------------------------------------------------
Input: n = 3, a = 2, b = 3, c = 5

no divisible by 2,3,or 5 are
2,3,4,5,6,8,9,10 and so on......

so n=3 number is 4

so find lcm?
binary search?

ab = 6
bc = 15
ca = 10
abc = 30

start=1 
end = 3*min(2,3,5) = 6
mid = 3
3//2 + 3//3 + 3//5 - 3//6 - 3//15 - 3//10 + 3//30 = 1+1+0-0-0-0+0=2<3? yes start=4

start=4 end=6 mid= 5
5//2 + 5//3 + 5//5 - 5//6 - 5//15 - 5//10 + 5//30 = 2+1+1-0-0-0+0=4>=3? yes end=4

start=4 end=4
4<4? F

return 4


"""

