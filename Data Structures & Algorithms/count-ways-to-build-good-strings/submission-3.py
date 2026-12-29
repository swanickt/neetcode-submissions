class Solution:
    def countGoodStrings(self, low: int, high: int, zero: int, one: int) -> int:

        # (a + b) mod M = ((a mod M) + (b mod M)) mod M

        # s[i] = the length of resulting strings of length i
        # answer = sum(s[low:high+1])
        # s[0] = 1

        # s[i] = s[i-zero] (if i-zero >= 0) + s[i-one] (if i-one>=0)

        
        M = 1000000007

        s = [0] * (high + 1)
        
        s[0] = 1

        for i in range(1, len(s)):

            if i - zero >= 0:
                s[i] += s[i-zero]
            if i - one >= 0:
                s[i] += s[i-one]
            
            s[i] %= M
        

        return sum(s[low:high+1]) % M



        
