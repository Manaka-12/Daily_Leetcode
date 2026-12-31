class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        first = set(edges[0])
        second = set(edges[1])
        ans, =  first & second
        return ans
    