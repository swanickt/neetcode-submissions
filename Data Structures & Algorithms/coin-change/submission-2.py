class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        
        # s[i] = fewest number of coins to make up amount i
        # Answer is s[amount] and s[0] = 0

        # if possible, s[i] = minimum(s[i-c] + 1) over coins c such that c <= i

        s = [0] * (amount + 1)
        
        for i in range(1, amount + 1):
            
            s[i] = amount + 1

            for coin in coins:
                if coin <= i:
                    if s[i-coin] >= 0:
                        s[i] = min(s[i], s[i-coin] + 1)
            
            if s[i] > amount:
                s[i] = -1
        
        return s[-1]
