class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if not s or not t: return False
        s_dict = {}
        for i, char in enumerate(s):
            if s_dict.get(char, None) is not None:
                s_dict[char] += 1
            else:
                s_dict[char] = 1

        for i, char in enumerate(t):
            if s_dict.get(char, None) is not None:
                s_dict[char] -= 1
                if s_dict[char] == 0:
                    del s_dict[char]
            else:
                return False

        if len(s_dict) > 0:
            return False

        return True