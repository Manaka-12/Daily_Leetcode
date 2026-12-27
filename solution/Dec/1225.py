class Solution:
    def flipLights(self, n: int, m: int) -> int:
        # 最初の3個で残りの電球の状態もすべて決まる
        n = min(n, 3)
        if m == 0:
            return 1
        elif m == 1:
            return [2, 3, 4][n - 1]
        elif m == 2:
            # n >= 3 では「④だけ」の状態が作れないので 7
            return [2, 4, 7][n - 1]
        else:
            return [2, 4, 8][n - 1]
