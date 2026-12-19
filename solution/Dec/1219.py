class Solution:
    def isPrefixString(self, s: str, words: List[str]) -> bool:
        # pre: s のうち、すでに一致した文字数
        pre = 0
        for word in words:
            # s をちょうど作りきれた
            if pre == len(s):
                return True
            ind = len(word)
            if s[pre:pre + ind] != word:
                return False
            pre += ind

        # words を使い切った時点で s を作りきれているか
        return pre == len(s)
