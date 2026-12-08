import heapq

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heapq.heapify_max(stones)
        while len(stones) > 1:
            stone_survivor = 0
            stone1 = heapq.heappop_max(stones)
            stone2 = heapq.heappop_max(stones)
            if stone1 == stone2:
                continue
            elif stone1 > stone2:
                stone_survivor = stone1 - stone2
            else:
                stone_survivor = stone2 - stone1

            heapq.heappush_max(stones, stone_survivor)
        if stones:
            return stones[0]
        else:
            return 0
