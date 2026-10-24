"""
Problem Link : https://leetcode.com/problems/count-days-spent-together/
Platform     : LeetCode
Difficulty   : Easy
"""

class Solution:
    def countDaysTogether(
        self, arriveAlice: str, leaveAlice: str, arriveBob: str, leaveBob: str
    ) -> int:

        count = 0
        monthList = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

        first = max(arriveAlice, arriveBob)
        last = min(leaveAlice, leaveBob)

        if first > last:
            return 0

        firstmonth = int(first[0:2])
        firstday = int(first[3:])

        lastmonth = int(last[0:2])
        lastday = int(last[3:])

        if firstmonth == lastmonth:
            return lastday - firstday + 1

        count = monthList[firstmonth - 1] - firstday + 1

        for month in range(firstmonth + 1, lastmonth):
            count += monthList[month - 1]

        count += lastday

        return count


"""
tc: O(1)
sc: O(1)

goal - Return the total number of days that Alice and Bob are in Rome together.

Approach:

First shared day → later arrival date.
Last shared day → earlier departure date.

Input: arriveAlice = "08-15", leaveAlice = "08-18", arriveBob = "08-16", leaveBob = "08-19"

alice - aug 15 - aug 18
bob - aug 16 to aug 19

15,16,17,18,19

common is - 16,17,18 - 3

first = 08-16
last= 08-18

firstday=16
firstmonth=08
lastday=18
lastmonth=08

08==08?  yes
    count=18-16+1=3

---------------------------------------------------------------------------------------------------------

Input: arriveAlice = "10-01", leaveAlice = "10-31", arriveBob = "11-01", leaveBob = "12-31"


first = 11-01
last = 10-31

firstday=01
firstmonth=11
lastday=31
lastmonth=10


first>last ? yes so return 0
---------------------------------------------------------------------------------------------------------

Input: arriveAlice = "08-25", leaveAlice = "09-10", arriveBob = "08-30", leaveBob = "09-02"

first = 08-30
last = 09-02

first>last? no

firstmonth = 08
lastmonth= 09

firstday =30
lastday=2

09==09? no

count = monthlist[7] = 31-30+1=2

month ranges - 9,9 empty

count=2+2=4
---------------------------------------------------------------------------------------------------------

Input: arriveAlice = "01-20", leaveAlice = "03-10", arriveBob = "02-15", leaveBob = "04-05"

first = 02-15
last = 03 -10

first>last? no

firstmonth = 2
lastmonth= 3

firstday =15
lastday= 10

2==3? no

count=monthlist[1] = 28 - 15 +1 = 14

momth ranges = 3, 3 

count=14+10=24


"""

