class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        
        # s[i][j] = minimum path sum to (i, j)

        s = [[0] * len(grid[0]) for _ in grid]
        
        s[0][0] = grid[0][0]
        for j in range(1, len(s[0])):
            s[0][j] = s[0][j-1] + grid[0][j]
        
        for i in range(1, len(s)):
            s[i][0] = s[i-1][0] + grid[i][0]
        
        for i in range(1, len(s)):
            for j in range(1, len(s[0])):

                s[i][j] = min(s[i-1][j], s[i][j-1]) + grid[i][j]
        
        return s[-1][-1]