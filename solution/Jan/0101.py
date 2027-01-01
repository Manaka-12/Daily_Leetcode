# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        l = 1
        r = n
        
        while l < r:
            cur = (l+r)//2
            if isBadVersion(cur):
                r = cur
            else:
                l = cur +1
        return r
