class Solution:
    def numSubarrayProductLessThanK(self, nums: List[int], k: int) -> int:
        
        count = 0

        L = 0
        current_prod = 1
        
        for R, num in enumerate(nums):
            current_prod *= num

            while current_prod >= k and L < R:
                L += 1
                current_prod /= nums[L-1]
            
            if R == L:
                count += (nums[L] < k)
            else:
                count += R-L+1
        
        return count
            

