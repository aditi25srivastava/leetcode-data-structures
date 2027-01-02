class Solution(object):
    def minimumTotal(self, triangle):
        """
        :type triangle: List[List[int]]
        :rtype: int
        """
        n = len(triangle)
        dp = [[float('inf')] * n for _ in range(n)]

        def f(i, j):
            if i == n - 1:
                return triangle[i][j]

            if dp[i][j] != float('inf'):
                return dp[i][j]

            down = triangle[i][j] + f(i + 1, j)
            diagonal = triangle[i][j] + f(i + 1, j + 1)

            dp[i][j] = min(down, diagonal)
            return dp[i][j]

        return f(0, 0)