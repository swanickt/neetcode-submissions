class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
# At the end of each day, we can be in one of three situations



# State     Meaning

#   holding Maximum profit if we end today holding one share

#   sold    Maximum profit if we sold a share today

#   resting Maximum profit if we end today without a share and did not sell today


# Before day 0, we have no stock and profit 0.

# Holding or having sold is initially impossible.
        
        sold = float("-inf")
        hold = float("-inf")
        rest = 0

        for price in prices:

            # if we're holding at the end of the day, on the previous day, we either:
            #       - were already holding and continued today
            #       - we were resting (had no coin) and bought today

            next_holding = max(hold, rest - price)

            # if we're resting at the end of the day, on the previous day, we either:
            #       - were already resting and continued today
            #       - we sold that day

            next_rest = max(rest, sold)

            # if we sold today, on the previous day, we must have been holding

            next_sold = hold + price

            hold, rest, sold = next_holding, next_rest, next_sold
        
        return max(hold, rest, sold)






            


