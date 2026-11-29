class Solution:
    def isHappy(self, n: int) -> bool:
        my_set = set()
        while n != 1:
            n = sum([int(i)**2 for i in str(n)])
            if n not in my_set:
                my_set.add(n)
            else:
                return False
        return True