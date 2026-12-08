class Solution:
    # 累積和: prefix[i] = nums[0] + ... + nums[i-1]
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)

        prefix = [0] * (n + 1)
        for i, num in enumerate(nums):
            prefix[i + 1] = prefix[i] + num

        min_val = float('inf')
        ans = 0

        for i in range(1, n + 1):       # 左側の要素数 i (= index i-1 で区切る)
            left = prefix[i] // i

            if i == n:                  # 右側が空なら平均は 0
                right = 0
            else:
                right = (prefix[n] - prefix[i]) // (n - i)

            ans_val = abs(left - right)

            if ans_val < min_val:       # < なので同じ値なら小さい index が残る
                min_val = ans_val
                ans = i - 1

        return ans


class SolutionO1:
    # 左の和を持ちながら走査し、右の和は total - left で求める
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        total = sum(nums)
        left_sum = 0

        min_val = float('inf')
        ans = 0

        for i, num in enumerate(nums):
            left_sum += num
            left = left_sum // (i + 1)
            right = (total - left_sum) // (n - i - 1) if i < n - 1 else 0

            diff = abs(left - right)
            if diff < min_val:
                min_val = diff
                ans = i

        return ans
