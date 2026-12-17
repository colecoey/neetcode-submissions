class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        heapq.heapify_max(nums)
        self.largest = [k, nums]

    def add(self, val: int) -> int:
        nums = self.largest[1]
        heapq.heappush_max(nums, val)
        temp = []
        kth = 0
        for i in range(0, self.largest[0]):
            kth = heapq.heappop_max(nums)
            temp.append(kth)

        for n in temp:
            heapq.heappush_max(nums, n)

        return kth
