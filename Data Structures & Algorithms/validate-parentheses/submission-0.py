class Solution:
    def isValid(self, s: str) -> bool:
        if not s: return False

        parentheses = {')': '(', '}': '{', ']': '['}
        p_order_list = []

        parentheses_openers = parentheses.values()
        parentheses_closers = parentheses.keys()
        for i in range(len(s)):
            if s[i] in parentheses_openers:
                p_order_list.append(s[i])
            if s[i] in parentheses_closers:
                if not p_order_list: return False
                if p_order_list.pop() != parentheses[s[i]]:
                    return False
        if len(p_order_list) > 0:
            return False
        return True