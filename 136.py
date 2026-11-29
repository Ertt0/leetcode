class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        my_set = set()
        for i in range(len(nums)):
            if nums[i] not in my_set:
                my_set.add(nums[i])
            else:
                my_set.remove(nums[i])
        return my_set.pop()