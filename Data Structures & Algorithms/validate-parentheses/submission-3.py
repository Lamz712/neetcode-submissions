class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        matching = {')': '(', '}': '{', ']': '['}
        for char in s:
            if char in '[{(':
                stack.append(char)
            else:
                if len(stack) == 0:
                    return False
                if stack[len(stack) - 1] == matching[char]: stack.pop()
                else: return False

        if len(stack) == 0:
            return True
        else:
            return False