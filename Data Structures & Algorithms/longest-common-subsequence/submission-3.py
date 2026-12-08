class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        n1, n2 = len(text1), len(text2)

        # make text1 always the bigger text
        if n1 < n2:
            n1, n2 = n2, n1
            text1, text2 = text2, text1
        
        # represents the length of the longest common subsequence between text2[:i] and text1[:j]
        dp = [[0] * (n1+1) for _ in range(n2+1)]
        
        # I added padding so I can use dp[i-1], dp[j-1] freely
        for i in range(1, n2+1):
            char = text2[i-1]
            for j in range(1, n1+1):
                if char == text1[j-1]:
                    dp[i][j] = dp[i-1][j-1] + 1
                else:
                    dp[i][j] = max(dp[i-1][j], dp[i][j-1])
                
        return dp[-1][-1]


        




