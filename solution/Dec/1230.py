class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        check_dict = Counter(arr)
        distinct = [(key, value) for key, value in check_dict.items() if value == 1]

        return distinct[k-1][0] if len(distinct) >= k else ""