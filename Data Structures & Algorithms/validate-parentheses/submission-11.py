class Solution:
    def isValid(self, s: str) -> bool:
        library = {
            ")":"(",
            "}":"{",
            "]":"["
        }
        stack = []
        for char in s:
            if char in library:
                if stack and stack[-1] == library[char]:
                    stack.pop()
                else:  
                    return False    
            else:
                stack.append(char)
        return not stack
