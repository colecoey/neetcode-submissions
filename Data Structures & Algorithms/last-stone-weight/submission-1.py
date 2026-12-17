class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        stones = [-i for i in stones]
        heapq.heapify(stones)

        while len(stones) > 1:
            y = heapq.heappop(stones)
            x = heapq.heappop(stones)
            if x > y:
                y = y - x
                y * -1
                heapq.heappush(stones, y)
        
        return (stones[0] * -1 if stones else 0)
