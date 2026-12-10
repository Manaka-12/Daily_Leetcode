class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:

        pos = {val: ind for ind, val in enumerate(nums)}  # {1:0, 2:1, 4:2, 6:3}
        for a, b in operations:
            ind = pos.pop(a)
            nums[ind] = b
            pos[b] = ind
        return nums