class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 1:
            return 1

        if n == 2:
            return 2 if nums[0] < nums[1] else 1

        dp = [1] * n  # dp[i] represents the max length of increasing subsequence ending at i
        dp[1] = 2 if nums[0] < nums[1] else 1
        
        for i in range(2, n):
            for j in range(i):
                if nums[j] < nums[i]:
                    dp[i] = max(dp[i], dp[j] + 1)
        
        return max(dp)


