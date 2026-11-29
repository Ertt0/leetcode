from collections import Counter
class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        count = Counter(nums)
        sort_count = sorted(count.items(), key=lambda x: x[1], reverse=True)
        return [i[0] for i in sort_count[:k]]
res = Solution().topKFrequent([1,1,1,2,2,3], 2)
res1 = Solution().topKFrequent([1], 1)
print(res, res1)