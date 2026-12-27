class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        # count: 各電球を切り替えた回数
        count = [0] * 100
        for ind in bulbs:
            count[ind - 1] += 1

        # 奇数回切り替えた電球だけがついている
        return [ind for ind in range(1, 101) if count[ind - 1] % 2 == 1]
