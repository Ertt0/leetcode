class Solution:
    def subarraySum(self, nums: list[int], k: int) -> int:
        pref = 0
        d = {0:1}
        res = 0
        for i in nums:
            pref += i
            if pref - k in d:
                res += d[pref - k]
            if pref not in d:
                d[pref] = 1
            else:
                d[pref] += 1
        return res
