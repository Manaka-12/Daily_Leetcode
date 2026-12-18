class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)

        # 累積和
        pn = [0] * (n + 1)
        pc = [0] * (n + 1)
        for i in range(n):
            pn[i + 1] = pn[i] + nums[i]
            pc[i + 1] = pc[i] + cost[i]
        total = pc[n]

        # Σ k * i * (i 番目の cost 和) = Σ_j k * (j 番目の開始位置以降の cost 和)
        # → 部分配列を l から始めるたびに k * (cost[l:] の和) を先払いすれば i を覚えなくてよい

        # dp[r]: 先頭 r 個 (nums[0..r-1]) を分けたときの最小コスト
        dp = [float('inf')] * (n + 1)
        dp[0] = 0
        for r in range(1, n + 1):
            for l in range(r):
                # 区間 [l, r) を最後の部分配列にする
                dp[r] = min(dp[r],
                            dp[l] + pn[r] * (pc[r] - pc[l]) + k * (total - pc[l]))
        return dp[n]
