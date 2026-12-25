class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        s = list(s)
        for p in s:
            if (p == "(") or (p == "{") or (p == "["):
                stack.append(p)
            else:
                if not stack:
                    return False
                top = stack.pop()
                if (top == "(" and p != ")") or (top == "{" and p != "}") or (top == "[" and p != "]"):
                    return False
        if not stack:
            return True
        return False