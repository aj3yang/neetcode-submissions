class Solution:
    def isHappy(self, n: int) -> bool:
        seen = set()

        while n not in seen:
            seen.add(n)
            s = str(n)
            n = 0
            for i in s:
                 n += int(i) ** 2

            if n == 1:
                return True

        return False