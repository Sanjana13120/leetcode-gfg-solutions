"""
Problem Link : https://leetcode.com/problems/product-of-the-last-k-numbers/
Platform     : LeetCode
Difficulty   : Medium
"""

class ProductOfNumbers:

    def __init__(self):
        self.prefix = [1]

    def add(self, num: int) -> None:
        if num == 0:
            self.prefix = [1]

        else:
            self.prefix.append(self.prefix[-1] * num)

    def getProduct(self, k: int) -> int:
        if k >= len(self.prefix):
            return 0

        return self.prefix[-1] // self.prefix[-(k + 1)]


# Your ProductOfNumbers object will be instantiated and called as such:
# obj = ProductOfNumbers()
# obj.add(num)
# param_2 = obj.getProduct(k)


"""

tc: O(1)
sc: O(n)


add - to append the num
getProduct - product of k int

approach: prefix product

"""

