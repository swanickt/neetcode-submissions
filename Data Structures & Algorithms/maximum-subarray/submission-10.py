class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        
        best = float("-inf")
        curr = 0

        for num in nums:
            curr += num
            best = max(best, curr)
            
            curr = 0 if curr < 0 else curr
        
        return best