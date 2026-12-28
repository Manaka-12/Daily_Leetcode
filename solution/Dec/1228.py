class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)

        diff = [0] * (n + 1)
        for i, v in enumerate(lights):
            if v != 0:
                diff[max(0, i - v)] += 1      # 照らし始め
                diff[min(n, i + v + 1)] -= 1  # 照らし終わりの次

        count = [0] * n
        cur = 0
        for i in range(n):
            cur += diff[i]
            count[i] = cur

        ans = 0
        i = 0
        while i < n:
            if count[i] == 0:
                ans += 1
                i += 3
            else:
                i += 1
        return ans
