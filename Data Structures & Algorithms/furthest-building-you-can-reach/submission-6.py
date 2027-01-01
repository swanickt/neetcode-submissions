import heapq

class Solution:
    def furthestBuilding(self, heights: List[int], bricks: int, ladders: int) -> int:
        
        # want to use ladders on the tallest increases, but might need to retroactively swap a ladder climb with bricks for a new tallest climb

        # maintain a min heap of heights (of at most the length of ladders we have available). So we use ladders until we're out.

        # then, if we encounter a climb and it is larger than the min heap element (i.e., smallest climb we've used a ladder on). We use swap (heapreplace) the ladder for this new climb and assign the bricks to that old climb. o.w., we just use the bricks on the new climb. In either case, if we don't have enough bricks, we stop.

        ladder_climbs = []

        for i in range(len(heights) - 1):

            if heights[i] >= heights[i+1]:
                continue
            
            climb = heights[i+1] - heights[i]

            if ladders > 0:
                heapq.heappush(ladder_climbs, climb)
                ladders -= 1

            elif ladder_climbs and climb > ladder_climbs[0]:       
                bricks -= ladder_climbs[0]
                heapq.heapreplace(ladder_climbs, climb)

            else:
                bricks -= climb
            
            if bricks < 0:
                return i
    
        return len(heights) - 1