class Solution:
    # 貪欲: 右に置けるなら右を優先
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        ans = 0
        i = 0
        while i < n:
            if hamsters[i] == 'H':
                if i + 1 < n and hamsters[i + 1] == '.':
                    ans += 1
                    i += 3      # i+2 の H はこのバケツで食べられる
                    continue
                elif i - 1 >= 0 and hamsters[i - 1] == '.':
                    ans += 1
                else:
                    return -1
            i += 1
        return ans


class SolutionMath:
    # 数え上げ: H の数 - 重ならない "H.H" の数
    def minimumBuckets(self, hamsters: str) -> int:
        s = hamsters
        if s == 'H' or 'HHH' in s or s.startswith('HH') or s.endswith('HH'):
            return -1
        return s.count('H') - s.count('H.H')
