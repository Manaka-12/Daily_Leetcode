class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n1, n2 = len(s1), len(s2)

        # i: s1 を読んだ位置, j: s2 を読んだ位置
        # diff: s1 が s2 より何文字先に進んでいるか（負なら s2 が先）
        @lru_cache(None)
        def dfs(i, j, diff):
            if i == n1 and j == n2:
                return diff == 0

            # s1 の数字 1桁, 2桁, 3桁と区切り方を全部試す
            if i < n1 and s1[i].isdigit():
                val, k = 0, i
                while k < n1 and s1[k].isdigit():
                    val = val * 10 + int(s1[k])
                    k += 1
                    if dfs(k, j, diff + val):
                        return True
                return False

            # s2 の数字
            if j < n2 and s2[j].isdigit():
                val, k = 0, j
                while k < n2 and s2[k].isdigit():
                    val = val * 10 + int(s2[k])
                    k += 1
                    if dfs(i, k, diff - val):
                        return True
                return False

            if diff > 0:
                return j < n2 and dfs(i, j + 1, diff - 1)
            
            if diff < 0:
                return i < n1 and dfs(i + 1, j, diff + 1)

            return i < n1 and j < n2 and s1[i] == s2[j] and dfs(i + 1, j + 1, 0)

        return dfs(0, 0, 0)
