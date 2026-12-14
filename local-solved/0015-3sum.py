# 15. 3Sum
# Difficulty: Medium
# Link: https://leetcode.com/problems/3sum
#
# ----------------------------------------------------------------------
#
# Given an integer array nums, return all the triplets `[nums[i], nums[j], nums[k]]` such that `i != j`, `i != k`, and `j != k`, and `nums[i] + nums[j] + nums[k] == 0`.
#
# Notice that the solution set must not contain duplicate triplets.
#
# Example 1:
#
# Input: nums = [-1,0,1,2,-1,-4]
# Output: [[-1,-1,2],[-1,0,1]]
# Explanation:
# nums[0] + nums[1] + nums[2] = (-1) + 0 + 1 = 0.
# nums[1] + nums[2] + nums[4] = 0 + 1 + (-1) = 0.
# nums[0] + nums[3] + nums[4] = (-1) + 2 + (-1) = 0.
# The distinct triplets are [-1,0,1] and [-1,-1,2].
# Notice that the order of the output and the order of the triplets does not matter.
#
# Example 2:
#
# Input: nums = [0,1,1]
# Output: []
# Explanation: The only possible triplet does not sum up to 0.
#
# Example 3:
#
# Input: nums = [0,0,0]
# Output: [[0,0,0]]
# Explanation: The only possible triplet sums up to 0.
#
# Constraints:
#
# - `3 <= nums.length <= 3000`
# - `-10^5 <= nums[i] <= 10^5`
#
# ----------------------------------------------------------------------
# Solution
# ----------------------------------------------------------------------

# class Solution:
#     def threeSum(self, nums: list[int]) -> list[list[int]]:
#         n=len(nums)
#         res=[]
#         nums=sorted(nums)
#         mp=defaultdict(int)
#         for num in nums:
#             mp[num]+=1
#         for i in range(n):
#             mp[i]-=1
#             if(i>0 and nums[i-1]==nums[i]):
#                 continue
#             for j in range(i+1,n):
#                 mp[j]-=1
#                 if(j>i+1 and nums[j-1]==nums[j]):
#                     continue
#                 target=-(nums[i]+nums[j])
#                 if(mp[target]>0):
#                     res.append([nums[i],nums[j],target])
#             for j in range(i+1,n):
#                 mp[j]+=1
#         return res

#         # for i,num in enumerate(hs):
#         #     # sum=num
#         #     for j,num2 in enumerate(hs[i+1:]):
#         #         if(num+num2 in hs[j+1:] and sorted([num,num2,num+num2]))

            
#         n=len(nums)
#         res=[]
#         for i in range(n):
#             for j in range(i+1,n):
#                 for k in range(j+1,n):
#                     if(nums[i]+nums[j]+nums[k]==0):
#                         item=sorted([nums[i],nums[j],nums[k]])
#                         if(item in res):
#                             continue
#                         res.append(item)
#         return res

class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        count = defaultdict(int)
        for num in nums:
            count[num] += 1

        res = []
        for i in range(len(nums)):
            count[nums[i]] -= 1
            if i and nums[i] == nums[i - 1]:
                continue

            for j in range(i + 1, len(nums)):
                count[nums[j]] -= 1
                if j - 1 > i and nums[j] == nums[j - 1]:
                    continue
                target = -(nums[i] + nums[j])
                if count[target] > 0:
                    res.append([nums[i], nums[j], target])

            for j in range(i + 1, len(nums)):
                count[nums[j]] += 1
        return res
