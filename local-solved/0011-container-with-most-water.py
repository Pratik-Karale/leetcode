# 11. Container With Most Water
# Difficulty: Medium
# Link: https://leetcode.com/problems/container-with-most-water
#
# ----------------------------------------------------------------------
#
# You are given an integer array `height` of length `n`. There are `n` vertical lines drawn such that the two endpoints of the `i-th` line are `(i, 0)` and `(i, height[i])`.
#
# Find two lines that together with the x-axis form a container, such that the container contains the most water.
#
# Return the maximum amount of water a container can store.
#
# Notice that you may not slant the container.
#
# Example 1:
#
# Input: height = [1,8,6,2,5,4,8,3,7]
# Output: 49
# Explanation: The above vertical lines are represented by array [1,8,6,2,5,4,8,3,7]. In this case, the max area of water (blue section) the container can contain is 49.
#
# Example 2:
#
# Input: height = [1,1]
# Output: 1
#
# Constraints:
#
# - `n == height.length`
# - `2 <= n <= 10^5`
# - `0 <= height[i] <= 10^4`
#
# ----------------------------------------------------------------------
# Solution
# ----------------------------------------------------------------------

class Solution:
    def maxArea(self, height: List[int]) -> int:
        n=len(height)
        l,r=0,n-1
        maxAr=0
        while(l<r):
            ar=(r-l)*min(height[l],height[r])
            if(ar>maxAr):
                    maxAr=ar
            if(height[l]<=height[r]):
                l+=1
            else:
                r-=1
        return maxAr


        pref=[i*j for i,j in enumerate(height)]
        for i in range(n):
            j=n-1
            while(i<j):
                if(height[i]>height[j]):
                    ar=pref[j]-height[i]*i
                else:
                    ar=pref[i]-height[j]*j
                if(ar>maxAr):
                    # print(j,height[j],i,height[i])
                    maxAr=ar
                j-=1
        return maxAr

        maxL=l
        maxR=r
        while(l<r):
            
            l+=1
            r-=1
