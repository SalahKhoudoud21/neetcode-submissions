class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        n = len(s)
        if n == 1:
            if s[0] in wordDict:
                return True
        
        dp = [False] * n # represents whether the substring from index 0 through index i can be completely segmented into valid dictionary words.
        dp[0] = True if s[0] in wordDict else False

        for i in range(1, n):
            for j in range(i):
                if dp[j]:
                    substr = s[j+1: i + 1]
                    if substr in wordDict:
                        dp[i] = True
                        break
            if not dp[i]:
                dp[i] = True if s[:i+1] in wordDict else False
            
            
        return dp[-1]

                        
                        