'''class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        nums.sort()
        for i in range(len(nums)-1):
            if nums[i+1] != nums[i] + 1:
                return nums[i]+1
        if len(nums) not in nums:
            return len(nums)'''

class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        n = len(nums)
        targ_sum = (1 + n) * n / 2
        cur_sum = sum(nums)
        return int(targ_sum - cur_sum)

