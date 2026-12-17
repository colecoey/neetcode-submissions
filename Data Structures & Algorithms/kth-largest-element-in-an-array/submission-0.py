class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        nums = [-i for i in nums]
        heapq.heapify(nums)

        for i in range(k):
            kth = heapq.heappop(nums)

        return (kth * -1)