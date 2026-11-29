class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        nums.sort()
        my_set = set()
        k = 0
        i = 0
        while i < len(nums):
            if nums[i] not in my_set:
                my_set.add(nums[i])
                nums[k] = nums[i]
                k += 1
                i += 1
            else:
                i += 1 
                
        return k
