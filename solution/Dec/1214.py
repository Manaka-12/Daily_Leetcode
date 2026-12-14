# reference https://leetcode.com/problems/count-fertile-pyramids-in-a-land/solutions/8646263/a-pyramid-scheme-that-works-dp-bitmasks-7qpn0
class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        def count(G: list[list[int]]) -> int:
            ans, prv = 0, [0] * len(G[0])
            for row in G:
                cur = row[:]
                for c in range(1, len(row) - 1):
                    if row[c]:
                        above = min(prv[c - 1], prv[c], prv[c + 1])
                        cur[c] += above
                        ans += above
                prv = cur

            return ans

        return count(grid) + count(grid[::-1])

# Bit Mask

class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        w = len(grid[0]) + 1
        digits = bytes.maketrans(b'\0\1', b'01')

        def count(G: list[list[int]]) -> int:
            land = int(b'0'.join(bytes(row).translate(digits) for row in G), 2)

            ans, prv = 0, land
            while prv:
                above = prv >> w
                cur = land & (above << 1) & above & (above >> 1)
                ans += cur.bit_count()
                prv = cur

            return ans

        return count(grid) + count(grid[::-1])