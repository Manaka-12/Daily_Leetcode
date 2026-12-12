class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        new_num = [abs(num) for num in nums]
        new_num.sort()

        return new_num[-1] * new_num[-2] * 10**5
