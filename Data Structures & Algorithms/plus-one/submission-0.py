class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        carry_over = 1
        for i in range(len(digits) - 1, -1, -1):
            sum = digits[i] + carry_over
            if sum != 10:
                digits[i] = sum
                break
            if sum == 10:
                digits[i] = 0
                if i == 0:
                    digits.insert(0, 1)
        return digits
