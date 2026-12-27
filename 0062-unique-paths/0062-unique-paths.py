class Solution(object):
    def uniquePaths(self, m, n):
        """
        :type m: int
        :type n: int
        :rtype: int
        """
        dp = [[0] * n for _ in range(m)]
        dp[m-1][n-1] = 1
        for i in range(m-1,-1,-1):
            for j in range(n-1,-1,-1):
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

        