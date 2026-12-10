class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        k = m + n - 1
        i = m - 1
        j = n - 1
        if not nums1:
            return nums2
        elif not nums2:
            return nums1
        
        while i >= 0 and j >= 0:
            if nums1[i] >= nums2[j]:
                nums1[k], nums1[i] = nums1[i], nums1[k]
                k -= 1
                i -= 1
            elif nums2[j] > nums1[i]:
                nums1[k], nums2[j] = nums2[j], nums1[k]
                k -= 1
                j -= 1
        while j >= 0:
            nums1[k] = nums2[j]
            k -= 1
            j -= 1