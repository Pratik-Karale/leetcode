# 485. Max Consecutive Ones
# Difficulty: Easy
# Link: https://leetcode.com/problems/max-consecutive-ones
#
# ----------------------------------------------------------------------
#
# Given a binary array `nums`, return the maximum number of consecutive `1`'s in the array.
#
# Example 1:
#
# Input: nums = [1,1,0,1,1,1]
# Output: 3
# Explanation: The first two digits or the last three digits are consecutive 1s. The maximum number of consecutive 1s is 3.
#
# Example 2:
#
# Input: nums = [1,0,1,1,0,1]
# Output: 2
#
# Constraints:
#
# - `1 <= nums.length <= 10^5`
# - `nums[i]` is either `0` or `1`.
#
# ----------------------------------------------------------------------
# Solution
# ----------------------------------------------------------------------

class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        curr_count=0
        best=0
        for i in range(len(nums)):
            if(nums[i]==1):
                curr_count+=1
            if(nums[i]==0 or i==len(nums)-1):
                best=max(best,curr_count)
                curr_count=0
        return best
