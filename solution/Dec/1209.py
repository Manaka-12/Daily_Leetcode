class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        ok = set((a, b) for a, b in mappings)   # 同じ old に複数の new があり得るのでペアで持つ
        n, m = len(s), len(sub)

        for i in range(n - m + 1):
            for j in range(m):
                c, t = sub[j], s[i + j]
                if c != t and (c, t) not in ok:  # そのままでも置換しても合わない
                    break
            else:                               # break せずに最後まで一致した
                return True

        return False


class SolutionTable:
    # ok[old][new] を 128x128 の bool 表にしてハッシュを避ける
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        ok = [[False] * 128 for _ in range(128)]
        for a, b in mappings:
            ok[ord(a)][ord(b)] = True
        for c in range(128):                    # 同じ文字はそのまま一致
            ok[c][c] = True

        S = [ord(c) for c in s]
        T = [ord(c) for c in sub]
        n, m = len(S), len(T)

        for i in range(n - m + 1):
            if all(ok[T[j]][S[i + j]] for j in range(m)):
                return True

        return False
