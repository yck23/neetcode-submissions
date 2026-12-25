class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for bra in s:
            if bra in {'(', '{', '['}:
                stack.append(bra)
                continue
            if not stack:
                return False
            if (bra==')' and stack[-1]=='(') or (bra=='}' and stack[-1]=='{') or (bra==']' and stack[-1]=='['):
                stack.pop()
            else:
                return False
        if not stack:
            return True
        return False
