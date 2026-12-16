class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        if len(s1) + len(s2) != len(s3):
            return False

        dp = [[False] * (len(s2)+1) for _ in range(len(s1)+1)]
        dp[0][0] = True
        
        for i in range(len(s1)+1):
            for j in range(len(s2)+1):
                if i == 0 and j == 0:
                    continue
                
                len_sub_str = i + j
                index_s3 = len_sub_str - 1

                if i == 0:
                    if s2[j-1] == s3[index_s3]:
                        # only left
                        dp[0][j] = dp[0][j-1]
                    continue
                
                if j == 0:
                    if s1[i-1] == s3[index_s3]:
                        dp[i][0] = dp[i-1][0] # only up
                    continue
                
                if s1[i-1] == s3[index_s3] and s2[j-1] == s3[index_s3]:
                    dp[i][j] = dp[i-1][j] or dp[i][j-1]
                
                elif s1[i-1] == s3[index_s3]:
                    # see if previous s1 chars consumed or not
                    dp[i][j] = dp[i-1][j]
                
                elif s2[j-1] == s3[index_s3]:
                     # see if previous s2 chars consumed or not
                    dp[i][j] = dp[i][j-1]
                
                else:
                    continue

        
        return dp[-1][-1]
                

                

                

                
                 