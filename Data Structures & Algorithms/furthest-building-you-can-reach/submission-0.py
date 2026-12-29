import heapq

class Solution:
    def furthestBuilding(self, heights: List[int], bricks: int, ladders: int) -> int:
        

        # ladders should be used on largest "climbs"
        # Thus, we should retroactively keep track of largest climbs, assign ladders to them, and
        # use bricks for the rest, until we are out of bricks

        ladder_climbs = []

        ladders_used = 0
        bricks_used = 0

        for i in range(len(heights) - 1):
            
            current_climb = heights[i+1] - heights[i]
            
            if current_climb <= 0:
                continue
            
            if ladders - ladders_used > 0:
                ladders_used += 1
                heapq.heappush(ladder_climbs, current_climb)
            
            else:
                if ladders > 0:
                    if current_climb > ladder_climbs[0]:
                        bricks_used += ladder_climbs[0]
                        heapq.heapreplace(ladder_climbs, current_climb)

                    else:
                        bricks_used += current_climb
                
                else:
                    bricks_used += current_climb

                if bricks_used > bricks:
                    return i
            
        return len(heights) - 1







