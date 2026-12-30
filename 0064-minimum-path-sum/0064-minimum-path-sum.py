class Solution(object):
    def min(self, i ,j, grid,dp):
        if i == 0 and j == 0:
            return grid[i][j]
        if i < 0 or j < 0:
            return float('inf')
        if dp[i][j] != -1:
            return dp[i][j]    
        up = grid[i][j] + self.min(i-1,j,grid,dp)
        left = grid[i][j] + self.min(i,j-1,grid,dp)
        dp[i][j] = min(left,up)
        return dp[i][j]   
    def minPathSum(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """

        n = len(grid)
        m = len(grid[0])
        dp = [[-1] * m for _ in range(n)]
        return self.min(n-1, m-1, grid,dp)
        