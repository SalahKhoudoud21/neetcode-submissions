class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        if n == 1:
            return 0
        
        dp = [0] * n # dp[i] is maximal profit can be made at day i for each of the three states (rest, sell, hold)

        dp[0] = (0, 0, -prices[0])
        for i in range(1, n):
            prev_rest, prev_sell, prev_hold = dp[i-1]
            
            # rest is no held stock, no sold stock, no buying
            curr_rest = max(prev_rest, prev_sell)
            # sell is selling stock
            curr_sell = prev_hold + prices[i]
            # hold is holding a stock or buying a stock
            curr_hold = max(prev_hold, prev_rest - prices[i])

            dp[i] = (curr_rest, curr_sell, curr_hold)
        return max(dp[-1])
