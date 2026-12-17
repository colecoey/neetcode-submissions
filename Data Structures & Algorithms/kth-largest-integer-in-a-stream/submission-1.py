class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        heapq.heapify(nums)
        while len(nums) > k:
            heapq.heappop(nums)
        self.largest = [k, nums]

    def add(self, val: int) -> int:
        nums = self.largest[1]
        heapq.heappush(nums, val)
        if len(nums) > self.largest[0]:
            heapq.heappop(nums)
        return nums[0]