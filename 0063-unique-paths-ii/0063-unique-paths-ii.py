class Solution(object):
    def uniquePathsWithObstacles(self, obstacleGrid):
        """
        :type obstacleGrid: List[List[int]]
        :rtype: int
        """
        m = len(obstacleGrid)
        n = len(obstacleGrid[0])
        dp = [[0] * n for _ in range(m)]
        if obstacleGrid[m-1][n-1] == 1:
                return 0
        dp[m-1][n-1] = 1
        for i in range(m-1,-1,-1):
            for j in range(n-1,-1,-1):
                if obstacleGrid[i][j] == 1:
                    continue
                if i == m-1 and j == n-1:
                    continue
                if i+1 < m:
                    down = dp[i+1][j]
                else:
                    down = 0
                if j+1 < n:
                    right = dp[i][j+1]
                else:
                   right = 0    
                dp[i][j] = down + right 
        return dp[0][0]