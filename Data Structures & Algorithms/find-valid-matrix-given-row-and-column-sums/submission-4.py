class Solution:
    def restoreMatrix(self, rowSum: List[int], colSum: List[int]) -> List[List[int]]:
        
        matrix = [[0] * len(colSum) for _ in rowSum]

        #
        # [0, 0]    ->   [4, 0]  ->    [3, 1]
        # [0, 0]         [6, 0]        [0, 6]
        #

        for i in range(len(matrix)):
            matrix[i][0] = rowSum[i]
        
        for j in range(len(colSum) - 1):
            
            col_total = colSum[j]
            
            for i in range(len(rowSum)):
                if matrix[i][j] <= col_total:
                    col_total -= matrix[i][j]
                else:
                    matrix[i][j+1] += (matrix[i][j] - col_total)
                    matrix[i][j] -= (matrix[i][j] - col_total)
                    col_total = 0

        return matrix

        
