class Solution:
    def isValid(self, s: str) -> bool:
        docstring = {")":"(", "}":"{","]":"["}
        stack = []
        for char in s:
            if char in docstring:
                if not stack or stack.pop() != docstring[char]:
                    return False
            else:
                stack.append(char)
        return not stack
