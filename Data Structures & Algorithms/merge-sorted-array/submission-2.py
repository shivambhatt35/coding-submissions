class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """


        left, right = m-1, n-1
        pos = m+n-1


        while left >= 0 and right >= 0:

            if nums1[left] >= nums2[right]:
                nums1[pos] = nums1[left]
                left-=1
                pos-=1
            
            elif nums1[left] < nums2[right]:
                nums1[pos] = nums2[right]
                pos-=1
                right-=1

        while left >=0:
            nums1[pos] = nums1[left]
            pos-=1
            left-=1
        
        while right>=0:
            nums1[pos] = nums2[right]
            pos-=1
            right-=1
