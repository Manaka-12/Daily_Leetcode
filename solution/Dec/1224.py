from math import isqrt


class Solution:
    def bulbSwitch(self, n: int) -> int:
        # 約数の個数が奇数 = 平方数 なので、n 以下の平方数を数える
        return isqrt(n)
