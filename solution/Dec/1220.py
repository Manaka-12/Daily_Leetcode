class Solution:
    def subArrayRanges(self, nums: List[int]) -> int:
        # 全部分配列の最大値の合計
        def sum_max(a):
            n = len(a)
            total = 0
            # stack: index を、値が大きい順に積む
            stack = []
            for r in range(n + 1):
                while stack and (r == n or a[stack[-1]] <= a[r]):
                    mid = stack.pop()
                    left = stack[-1] if stack else -1
                    total += a[mid] * (mid - left) * (r - mid)
                stack.append(r)
            return total
        return sum_max(nums) + sum_max([-x for x in nums])
