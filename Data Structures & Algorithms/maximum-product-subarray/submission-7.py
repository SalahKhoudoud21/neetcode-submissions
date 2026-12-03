class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 1:
            return nums[0]
        
        max_prod = nums[0]
        min_prod = nums[0]
        # dp[i] = (maximum product, minimum product) of all contiguous subarrays ending at index i.
        max_so_far = nums[0]
        for i in range(1, n):
            max_prod, min_prod = max(nums[i], nums[i] * max_prod, nums[i] * min_prod), min(nums[i], nums[i] * max_prod, nums[i] * min_prod)
            max_so_far = max(max_prod, max_so_far)
            
        
        return max_so_far