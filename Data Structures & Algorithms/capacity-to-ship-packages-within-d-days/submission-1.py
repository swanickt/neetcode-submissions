class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        
        # binary search over possible max weight capacities
        # to find least possible 

        # let this least weight capacity be: W

        # brute force is: O(nW) (pseudopolynomial)
        
        def canShip(cap: int) -> bool: # O(n)
            # will assume cap >= max(weights)

            days_needed = 1

            current_ship_weight = weights[0]

            for i in range(1, len(weights)): # invariant: current_ship_weight <= cap
                
                current_ship_weight += weights[i]
                
                if current_ship_weight > cap:
                    current_ship_weight = weights[i]
                    days_needed += 1

                    if days_needed > days:
                        return False
            
            return True

        L = max(weights) # capacity has to be at least max weights
        
        R = sum(weights) # capacity can be no worse than total sum

        while L < R:
            
            m = (L + R) // 2
            if canShip(m):
                R = m
            else:
                L = m + 1

        return L
                




