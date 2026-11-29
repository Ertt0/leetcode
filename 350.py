from collections import Counter
class Solution:
    def intersect(self, nums1: list[int], nums2: list[int]) -> list[int]:
        res = []
        count1 = Counter(nums1)
        for i in nums2:
            if count1[i] > 0:
                res.append(i)
                count1[i] -= 1
        return res
        