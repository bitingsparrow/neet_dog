class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        l, r = 0, len(numbers) - 1

        while True:
            sum_2 = numbers[l] + numbers[r]
            if target == sum_2:
                return [l + 1, r + 1]
            if target > sum_2:
                l += 1
            else:
                r -= 1
