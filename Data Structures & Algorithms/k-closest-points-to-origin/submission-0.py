class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        o = [0, 0]
        heap = []
        res = []
        for p in points:
            distance = ((p[0] - o[0]) ** 2) + ((p[1] - o[1]) ** 2)
            pair = [distance, p]
            heapq.heappush(heap, pair)
        
        for i in range(k):
            res.append(heapq.heappop(heap)[1])
        return res




    

