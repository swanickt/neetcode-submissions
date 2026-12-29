class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        
        # at least, capacity has to be the max weight

        # it also can't be worse (lower being better) than the sum of all weights

        L = max(weights)

        R = sum(weights)

        def feasible_capacity(cap: int) -> bool:
            current_total = 0
            days_needed = 0
            for weight in weights:
                current_total += weight
                
                if current_total > cap:
                    days_needed += 1
                    current_total = weight
            
            if current_total > 0:
                days_needed += 1
            
            if days_needed > days:
                return False
            
            return True
        
        while L < R:
            m = (L + R) // 2
            
            if feasible_capacity(m):
                R = m
            
            else:
                L = m + 1
        
        return L
