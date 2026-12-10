class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        n = len(nums)
        if n == 1:
            return False
        
        if n == 2:
            return nums[0] == nums[1]
        
        target = sum(nums)
        if target % 2 != 0:
            return False
        
        target = target // 2
        dp = [False] * (target + 1)
        dp[0] = True
        for num in nums:
            for i in range(len(dp) - 1, -1, -1):
                if dp[i] == True:
                    continue
                
                if i - num >= 0:
                    dp[i] = dp[i-num]
                
        
        return dp[-1]
            

                    
        
         