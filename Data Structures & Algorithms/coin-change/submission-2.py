class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        n = len(coins)
        if amount == 0:
            return 0
        
        # dp[i] represents min amount of coins needed from available coins to form i
        dp = [0] * (amount + 1)
        dp[0] = 0
        dp[1] = 1 if 1 in coins else -1
        for i in range(2, amount + 1):
            min_amount = float('inf')
            for coin in coins:
                if i - coin >= 0 and dp[i-coin] != -1:
                    if dp[i-coin] < min_amount:
                        min_amount = dp[i-coin]
                       
            if min_amount == float('inf'):
                dp[i] = -1 # not possible
            
            else:
                dp[i] = min_amount + 1
        print(dp)
        return dp[-1]
            


        
