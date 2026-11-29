class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        def pascal(n,i):
            if i == n or i == 1:
                return 1
            return pascal(n-1, i) + pascal(n-1, i-1)
        res = [[pascal(k, i) for i in range(1, k+1)] for k in range(1, numRows+1)]
        return res