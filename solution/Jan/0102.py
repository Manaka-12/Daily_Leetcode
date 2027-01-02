class Solution:
    def secondHighest(self, s: str) -> int:
        largest = -1*float("inf")
        sec_largest =  -1*float("inf")
        for char in s:
            if char.isdigit():
                cur = int(char)
                if largest < cur:
                    sec_largest = largest
                    largest = cur

                    continue
                if sec_largest < cur and cur != largest:
                    sec_largest = cur

        return sec_largest if sec_largest != -1*float("inf") else -1

#別解
class Solution:
    def secondHighest(self, s: str) -> int:
        digits = sorted({int(c) for c in s if c.isdigit()})
        return digits[-2] if len(digits) >= 2 else -1