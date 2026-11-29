from collections import Counter
class Solution:
    def firstUniqChar(self, s: str) -> int:
        d = Counter(s)
        for i in range(len(s)):
            if d.get(s[i]) == 1:
                return i
        return -1