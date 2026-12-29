class Solution:
    def countFairPairs(self, nums: List[int], lower: int, upper: int) -> int:
        
        # trivial brute force baseline is check all pairs:
        # O(n^2) double loop

        # sort, then have two pointers

        nums.sort()

        def count_bounded(bound: int) -> int:
            L = 0
            R = len(nums) - 1

            count = 0

            while L < R:
                if nums[R] + nums[L] <= bound:
                    count += (R-L)
                    L += 1
                else:
                    R -= 1
            
            return count
        
        return count_bounded(upper) - count_bounded(lower - 1)

