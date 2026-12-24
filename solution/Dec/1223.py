class Solution:
    def appealSum(self, s: str) -> int:
        # last: 各文字が最後に出た位置（未出現は -1）
        last = [-1] * 26
        ans = 0
        for i, c in enumerate(s):
            # 文字を 0〜25 の添字に変換
            k = ord(c) - ord('a')
            # s[i] がその文字の最初の出現になる部分文字列の数 = 始点の数 * 終点の数
            ans += (i - last[k]) * (len(s) - i)
            last[k] = i
        return ans
