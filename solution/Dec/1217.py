class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)

        # left[i]: i で終わる等差部分配列の長さ
        left = [1] * n
        left[1] = 2
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left[i] = left[i - 1] + 1
            else:
                left[i] = 2

        # right[i]: i から始まる等差部分配列の長さ
        right = [1] * n
        right[n - 2] = 2
        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                right[i] = right[i + 1] + 1
            else:
                right[i] = 2

        ans = max(left)
        for i in range(n):
            # nums[i] を置き換えて、左右どちらか片方に繋げる
            if i > 0:
                ans = max(ans, left[i - 1] + 1)
            if i < n - 1:
                ans = max(ans, right[i + 1] + 1)

            # nums[i] を前後の平均に置き換えて、左右両方を繋げる
            if 0 < i < n - 1:
                s = nums[i + 1] - nums[i - 1]
                if s % 2 == 0:
                    d = s // 2
                    # 左右の等差の公差が d と一致するときだけ丸ごと繋がる
                    l = left[i - 1] if i >= 2 and nums[i - 1] - nums[i - 2] == d else 1
                    r = right[i + 1] if i + 2 < n and nums[i + 2] - nums[i + 1] == d else 1
                    ans = max(ans, l + 1 + r)
        return ans
