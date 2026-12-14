# 258. Add Digits
# Difficulty: Easy
# Link: https://leetcode.com/problems/add-digits
#
# ----------------------------------------------------------------------
#
# Given an integer `num`, repeatedly add all its digits until the result has only one digit, and return it.
#
# Example 1:
#
# Input: num = 38
# Output: 2
# Explanation: The process is
# 38 --> 3 + 8 --> 11
# 11 --> 1 + 1 --> 2
# Since 2 has only one digit, return it.
#
# Example 2:
#
# Input: num = 0
# Output: 0
#
# Constraints:
#
# - `0 <= num <= 2^31 - 1`
#
# Follow up: Could you do it without any loop/recursion in `O(1)` runtime?
#
# ----------------------------------------------------------------------
# Solution
# ----------------------------------------------------------------------

class Solution:
    def addDigits(self, num: int) -> int:
        # ournum=num
        # while ournum>9:
        #     sum=0
        #     for n in str(ournum):
        #         sum+=int(n)
        #     ournum=sum
        # return ournum
        if(num==0): 
            return 0
        return num%9 if num%9!=0 else 9
