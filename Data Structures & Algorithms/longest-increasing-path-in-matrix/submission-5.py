class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        rows, cols = len(matrix), len(matrix[0])

        dp = [[0]*cols for _ in range(rows)] # longest increasing path starting from each cell
        max_path = 0

        def dfs(r, c, prev_val):
            if r < 0 or c < 0 or r >= rows or c >= cols or matrix[r][c] <= prev_val:
                return 0
            
            if dp[r][c] != 0:
                return dp[r][c]
            
            res = 1
            res = max(res, 1 + dfs(r+1, c, matrix[r][c]))
            res = max(res, 1 + dfs(r-1, c, matrix[r][c]))
            res = max(res, 1 + dfs(r, c+1, matrix[r][c]))
            res = max(res, 1 + dfs(r, c-1, matrix[r][c]))

            dp[r][c] = res
            return res


        for i in range(rows):
            for j in range(cols):
                max_path = max(max_path, dfs(i, j, float('-inf')))

                
        return max_path
