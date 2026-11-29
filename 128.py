class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        if not nums:
            return 0
        nums.sort()
        max_len = 1
        cur_len = 1
        for i in range(len(nums)-1):
            if nums[i] == nums[i+1] - 1:
                cur_len += 1
                if max_len < cur_len:
                    max_len = cur_len
            elif nums[i] == nums[i+1]:
                continue
            else:
                cur_len = 1
        return max_len
res = Solution().longestConsecutive([1, 0, 1, 2])
print(res)
