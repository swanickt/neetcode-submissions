class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        # s[i] = best profit if we sell at day i

        # s[0] = 0 (can't have bought)

        # s[i] = prices[i] - (min price in s[:i])

        best = 0
        min_buy = prices[0]

        for i in range(1, len(prices)):
            best = max(best, prices[i] - min_buy)
            min_buy = min(min_buy, prices[i])
        
        return best