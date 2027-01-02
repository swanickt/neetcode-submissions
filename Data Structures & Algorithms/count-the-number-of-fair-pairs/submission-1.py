class Solution:
    def countFairPairs(self, nums: List[int], lower: int, upper: int) -> int:
        
        # If needed, can sort, because not concerned with contiguous blocks,
        # order of distinct index pairs, etc.

        # Important: nums entries can be negative. 

        # Brute force: check all pairs of indices and keep count: O(n^2)

        # O(n) (standard two pointer approach) might not be possible: without sorting, can't guarantee that increasing or decreasing a pointer will increase or decrease the sum (because of negative elements)

        # Thus, sort: O(nlogn)
        # Then take a two pointer approach on sorted nums

        nums.sort() # O(nlogn)

        def countBoundedPairs(upper_bound: int) -> int: # O(n)

            count = 0
            L = 0
            R = len(nums) - 1
            
            while L < R:
                if nums[L] + nums[R] <= upper_bound:
                    count += R - L
                    L += 1
                else:
                    R -= 1
            
            return count
            
        
        return countBoundedPairs(upper) - countBoundedPairs(lower - 1)


        
