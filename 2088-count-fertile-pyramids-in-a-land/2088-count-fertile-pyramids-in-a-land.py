class Solution(object):
    def countInvertedPyramids(self,grid):
        res = 0
        m = len(grid)
        n = len(grid[0])
        dp = [row[:] for row in grid]
        for i in range(1,m):
            for j in range(1,n-1):
                if grid[i][j] == 1:
                    dp[i][j] = 1 + min(dp[i-1][j-1],dp[i-1][j], dp[i-1][j+1])
                    res += dp[i][j] - 1
        return res 
    def countPyramids(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        res = self.countInvertedPyramids(grid)
        reversed_grid = grid[::-1]
        inverted_count = self.countInvertedPyramids(reversed_grid)
        res += inverted_count
        return res
        