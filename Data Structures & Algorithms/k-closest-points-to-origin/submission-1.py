class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = []
        res = []
        for p in points:
            distance = ((p[0] - 0) ** 2) + ((p[1] - 0) ** 2)
            pair = [distance, p]
            heap.append([distance, p])
        
        heapq.heapify(heap)
        
        for i in range(k):
            res.append(heapq.heappop(heap)[1])
        return res




    

