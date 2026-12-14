# 125. Valid Palindrome
# Difficulty: Easy
# Link: https://leetcode.com/problems/valid-palindrome
#
# ----------------------------------------------------------------------
#
# A phrase is a palindrome if, after converting all uppercase letters into lowercase letters and removing all non-alphanumeric characters, it reads the same forward and backward. Alphanumeric characters include letters and numbers.
#
# Given a string `s`, return `true` if it is a palindrome, or `false` otherwise.
#
# Example 1:
#
# Input: s = "A man, a plan, a canal: Panama"
# Output: true
# Explanation: "amanaplanacanalpanama" is a palindrome.
#
# Example 2:
#
# Input: s = "race a car"
# Output: false
# Explanation: "raceacar" is not a palindrome.
#
# Example 3:
#
# Input: s = " "
# Output: true
# Explanation: s is an empty string "" after removing non-alphanumeric characters.
# Since an empty string reads the same forward and backward, it is a palindrome.
#
# Constraints:
#
# - `1 <= s.length <= 2 * 10^5`
# - `s` consists only of printable ASCII characters.
#
# ----------------------------------------------------------------------
# Solution
# ----------------------------------------------------------------------

class Solution:
    def isPalindrome(self, s: str) -> bool:
        # st=[]
        # for c in s:
        #     if(c.upper()!=c.lower() or c in):
        #         st.append(c.lower())
        # s="".join(st)
        a=0
        b=len(s)-1
        while(a<b):
            if(not s[a].isalnum()):
                a+=1
                continue
            elif(not s[b].isalnum()):
                b-=1
                continue
            if(s[a].lower()!=s[b].lower()):
                return False
            a+=1
            b-=1
        return True
