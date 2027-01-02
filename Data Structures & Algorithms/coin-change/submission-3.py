class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        
        # s[i] = fewest number of coins to make up i

        # answer = s[n]

        # s[i] (if possible) = min(s[i-coin] + 1) for coin <= i

        # s[0] = 0

        s = [0] * (amount + 1)

        for i in range(1, amount+1):
            
            fewest = amount + 1
            
            for coin in coins:
                if coin <= i and s[i-coin] != -1:
                    fewest = min(fewest, s[i-coin]+1)
            
            s[i] = -1 if fewest == amount + 1 else fewest
        
        return s[-1]

