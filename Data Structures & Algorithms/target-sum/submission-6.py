class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        if len(nums) == 1:
            if nums[0] == 0:
                return 2 # + 0 and - 0
            return 1 if abs(target) == abs(nums[0]) else 0
        
        total_sum = sum(nums) # max we can produce with our numbers (without repitition)
        
        if abs(target) > total_sum:
            return 0 # cant reach target with our current numbers
        

        if (total_sum - target) % 2 != 0:
            return 0
        
        interest_sum = (total_sum - target)//2

        dp = [0] * (interest_sum + 1)
        dp[0] = 1
        for num in nums:
            for i in range(interest_sum, -1, -1):
                if i - num >= 0:
                    dp[i] += dp[i-num]
        
        return dp[-1]



                

                

