class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        my_dict = {}

        for i, num in enumerate(nums):
            j = target - num
            if j in my_dict:
                return [i, my_dict[j]]
            my_dict[num] = i