class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        # usually have value
        def knapsack(weights, k, ind, lookup={}):
            # k represents amount
            if k == 0:
                lookup[0] = 1
                return 1
            
            if (k,ind) in lookup:
                return lookup[(k,ind)]
            
            count = 0
            for i in range(len(weights)):
                if i >= ind and weights[i] <= k:
                    count += knapsack(weights, k - weights[i], i, lookup)
            lookup[(k,ind)] = count
            return lookup[(k,ind)]
        return knapsack(coins, amount, 0, {})

            
