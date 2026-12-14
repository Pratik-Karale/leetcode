# 49. Group Anagrams
# Difficulty: Medium
# Link: https://leetcode.com/problems/group-anagrams
#
# ----------------------------------------------------------------------
#
# Given an array of strings `strs`, group the anagrams together. You can return the answer in any order.
#
# Example 1:
#
# Input: strs = ["eat","tea","tan","ate","nat","bat"]
#
# Output: [["bat"],["nat","tan"],["ate","eat","tea"]]
#
# Explanation:
#
# - There is no string in strs that can be rearranged to form `"bat"`.
# - The strings `"nat"` and `"tan"` are anagrams as they can be rearranged to form each other.
# - The strings `"ate"`, `"eat"`, and `"tea"` are anagrams as they can be rearranged to form each other.
#
# Example 2:
#
# Input: strs = [""]
#
# Output: [[""]]
#
# Example 3:
#
# Input: strs = ["a"]
#
# Output: [["a"]]
#
# Constraints:
#
# - `1 <= strs.length <= 10^4`
# - `0 <= strs[i].length <= 100`
# - `strs[i]` consists of lowercase English letters.
#
# ----------------------------------------------------------------------
# Solution
# ----------------------------------------------------------------------

class Solution:
    def isAnagram(self,s,t):
        if(len(s)!=len(t)): return False
        map=[0]*26
        def get_i(char):
            return ord(char)-ord("a")

        for char in s:
            map[get_i(char)]+=1
        for char in t:
            if(map[get_i(char)]!=0):
                map[get_i(char)]-=1
            else:
                return False
        return True
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        map={}
        print(self.isAnagram("nat","atn"))
        print(self.isAnagram("nat","att"))
        for i in range(len(strs)):
            isAppended=False
            for word in map:
                if(self.isAnagram(word,strs[i])):
                    map[word].append(strs[i])
                    isAppended=True
                    break
            if(not isAppended):
                map[strs[i]]=[strs[i]]
        
        op=[]
        for word in map:
            op.append(map[word])
        return op
