class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        d = {}
        for i in range(len(nums)):
            if nums[i] in d:
                if abs(d.get(nums[i]) - i) <= k:
                    return True
                elif d.get(nums[i]) < i:
                    d[nums[i]] = i
            else:
                d[nums[i]] = i
        return False
         