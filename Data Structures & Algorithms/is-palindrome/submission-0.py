class Solution:
    def isPalindrome(self, s: str) -> bool:
        no_space_str = "".join(filter(str.isalnum, s))
        for i in range(len(no_space_str)//2):
            if no_space_str[i].lower() != no_space_str[-i-1].lower():
                return False
        return True
