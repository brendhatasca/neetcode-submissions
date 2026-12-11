class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        #set pointers
        # set to the last valid element of nums1
        i = m - 1
        # set to the last valid element of nums2
        j = n -1 
        # set to last write spot
        lastWrite = m + n - 1

        while(j >= 0):
            # check if last element of nums2 is greater than last valid el of nums1
            if (i < 0 or nums1[i] < nums2[j]):
                nums1[lastWrite] = nums2[j]
                j -= 1
            else:
                nums1[lastWrite] = nums1[i]
                i -= 1
            lastWrite -= 1