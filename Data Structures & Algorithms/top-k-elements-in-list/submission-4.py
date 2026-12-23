class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        minHeap = []
        count = {}
        for n in nums:
            count[n] = 1 + count.get(n, 0)

        for num, freq in count.items():
            minHeap.append((freq, num))

        heapq.heapify(minHeap)
        res = []
        while len(minHeap) > k:
            heapq.heappop(minHeap)
        for freq, num in minHeap:
            res.append(num)
        return res