# 347. Top K Frequent Elements
# Difficulty: Medium
# Link: https://leetcode.com/problems/top-k-frequent-elements
#
# ----------------------------------------------------------------------
#
# Given an integer array `nums` and an integer `k`, return the `k` most frequent elements. You may return the answer in any order.
#
# Example 1:
#
# Input: nums = [1,1,1,2,2,3], k = 2
#
# Output: [1,2]
#
# Example 2:
#
# Input: nums = [1], k = 1
#
# Output: [1]
#
# Example 3:
#
# Input: nums = [1,2,1,2,1,2,3,1,3,2], k = 2
#
# Output: [1,2]
#
# Constraints:
#
# - `1 <= nums.length <= 10^5`
# - `-10^4 <= nums[i] <= 10^4`
# - `k` is in the range `[1, the number of unique elements in the array]`.
# - It is guaranteed that the answer is unique.
#
# Follow up: Your algorithm's time complexity must be better than `O(n log n)`, where n is the array's size.
#
# ----------------------------------------------------------------------
# Solution
# ----------------------------------------------------------------------

# # class Solution:
# #     def topKFrequent(self, nums: List[int], k: int) -> List[int]:
# #         myMap={}
# #         # for i in range(k):
# #         #     myMap[i]=
# #         for i in range(len(nums)):
# #             if(nums[i] in myMap):
# #                 myMap[nums[i]]+=1
# #             else:
# #                 myMap[nums[i]]=1
        
# #         arr1=sorted(map(lambda x:(x[1],x[0]),myMap.items()))
# #         return list(map(lambda t:t[1],arr1[-k:]))
# class Solution:
#     def topKFrequent(self, nums: List[int], k: int) -> List[int]:
#         count = {}
#         freq = [[] for i in range(len(nums) + 1)]

#         for num in nums:
#             count[num] = 1 + count.get(num, 0)
#         for num, cnt in count.items():
#             freq[cnt].append(num)

#         res = []
#         for i in range(len(freq) - 1, 0, -1):
#             for num in freq[i]:
#                 res.append(num)
#                 if len(res) == k:
#                     return res

from collections import Counter, defaultdict

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # 1. Count frequencies using C-optimized Counter
        counts = Counter(nums)
        
        # 2. Group numbers by frequency using a hash map instead of a massive array
        freq_map = defaultdict(list)
        for num, freq in counts.items():
            freq_map[freq].append(num)
            
        # 3. Iterate backwards only from the maximum frequency found
        max_freq = max(freq_map.keys()) if freq_map else 0
        
        res = []
        for f in range(max_freq, 0, -1):
            if f in freq_map:
                res.extend(freq_map[f])
                if len(res) >= k:
                    return res[:k]
        return res
