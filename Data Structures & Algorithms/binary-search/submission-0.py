class Solution:
    def search(self, nums: List[int], target: int) -> int:
        index = len(nums)//2
        if nums[index] == target:
            return index
        elif index == 0:
            return -1
        elif nums[index] > target:
            return self.search(nums[:index], target)
        elif nums[index] < target:
            return_val = self.search(nums[index:], target)
            return -1 if return_val == -1 else index + return_val