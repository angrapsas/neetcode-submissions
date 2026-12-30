class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for ch in s:
            if ch in '({[':
                stack.append(ch)
            else:
                pairs = {'}': '{', ')': '(', ']': '['}
                if not stack or stack[-1] != pairs[ch]:
                    return False
                stack.pop()
        return not stack
                    

                