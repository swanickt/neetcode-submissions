class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        
        # s[i] = number of distinct combinations that make up amount i
        # s[0] = 1
        # answer: s[amount]

        # can't simply loop over amount and then loop over coins
        # need the reverse


        s = [1] + [0] * amount

        for coin in coins:
            for i in range(1, amount+1):
                if coin <= i:
                    s[i] += s[i-coin]
        
        return s[-1]

