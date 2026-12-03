class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 1:
            return nums[0]
        
        dp = [1] * n
        dp[0] = (nums[0], nums[0]) # dp[i] = (maximum product, minimum product) of all contiguous subarrays ending at index i.
        max_so_far = float('-inf')
        for i in range(1, n):
            dp[i] = max(nums[i], nums[i] * dp[i-1][0], nums[i] * dp[i-1][1]), min(nums[i], nums[i] * dp[i-1][0], nums[i] * dp[i-1][1])
            max_so_far = max(dp[i][0], max_so_far)
        
        return max_so_far



        
        