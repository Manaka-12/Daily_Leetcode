class Solution:
    def resultingString(self, s: str) -> str:

        stack = []
        for char in s:
            if not stack:
                stack.append(char)
                continue
            if (ord(char) - ord(stack[-1])) % 26 in (1, 25):
                stack.pop()
            else:
                stack.append(char)

        return "".join(stack)

            
