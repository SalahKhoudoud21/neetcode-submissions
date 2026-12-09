class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # rest, sell, holding a stock my 3 states

        n = len(prices) # days
        if n == 1:
            return 0

        dp = [0] * n # dp[i] represents the max profit we can make at on day i for each of the 3 states wether we skip, sell, buy
        dp[0] = (0, 0, -prices[0]) # no profit initially
 
        for i in range(1, n):
            prev_rest, prev_sell, prev_hold = dp[i-1]
            # rest is not owning a stock nor selling
            curr_rest = max(prev_sell, prev_rest)
            curr_sell = prices[i] + prev_hold
            curr_hold = max(prev_hold, prev_rest - prices[i])
            dp[i] = (curr_rest, curr_sell, curr_hold)
        
        return max(dp[-1])
            
