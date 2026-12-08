class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        dp = [[0] * n for _ in range(m)] # dp[i][j] represents how many unique ways to reach this cell

        # cells right below the person can only be reached one way (going straight down)
        for i in range(m):
            dp[i][0] = 1
        
        # cells on the same row of the person can only be reached one way (going straight right)
        for j in range(n):
            dp[0][j] = 1
        
        for i in range(1, m):
            for j in range(1, n):
                # how many ways we can reach the cell above it and the cell on its left
                dp[i][j] = dp[i-1][j] + dp[i][j-1]
        
        return dp[-1][-1]
        

        
        