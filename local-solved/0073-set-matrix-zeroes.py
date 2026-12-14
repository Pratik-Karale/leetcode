# 73. Set Matrix Zeroes
# Difficulty: Medium
# Link: https://leetcode.com/problems/set-matrix-zeroes
#
# ----------------------------------------------------------------------
#
# Given an `m x n` integer matrix `matrix`, if an element is `0`, set its entire row and column to `0`'s.
#
# You must do it in place.
#
# Example 1:
#
# Input: matrix = [[1,1,1],[1,0,1],[1,1,1]]
# Output: [[1,0,1],[0,0,0],[1,0,1]]
#
# Example 2:
#
# Input: matrix = [[0,1,2,0],[3,4,5,2],[1,3,1,5]]
# Output: [[0,0,0,0],[0,4,5,0],[0,3,1,0]]
#
# Constraints:
#
# - `m == matrix.length`
# - `n == matrix[0].length`
# - `1 <= m, n <= 200`
# - `-2^31 <= matrix[i][j] <= 2^31 - 1`
#
# Follow up:
#
# - A straightforward solution using `O(mn)` space is probably a bad idea.
# - A simple improvement uses `O(m + n)` space, but still not the best solution.
# - Could you devise a constant space solution?
#
# ----------------------------------------------------------------------
# Solution
# ----------------------------------------------------------------------

class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        init_row_zero=False
        for i in matrix[0]:
            if i ==0:
                init_row_zero=True
        init_col_zero=False
        for j in range(len(matrix)):
            if matrix[j][0]==0:
                init_col_zero=True

        for r in range(1,len(matrix)):
            for c in range(1,len(matrix[0])):
                if matrix[r][c]==0:
                    matrix[0][c]=0
                    matrix[r][0]=0
        
        for r in range(1,len(matrix)):
            for c in range(1,len(matrix[0])):
                if matrix[r][0]==0 or matrix[0][c]==0:
                    matrix[r][c]=0
        if init_row_zero:
            for i in range(len(matrix[0])):
                matrix[0][i]=0
        if init_col_zero:
            for i in range(len(matrix)):
                matrix[i][0]=0
