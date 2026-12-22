class Solution:
    def rob(self, nums: List[int]) -> int:
        return max(self.rob_duet(nums))

    def rob_duet(self, nums: list[int]) -> tuple[int, int]:
        if len(nums) == 1:
            return nums[0], 0

        num_0, num_1 =  self.rob_duet(nums[1:])
        num_3 = nums[0] + num_1
        if num_3 > num_0:
            return num_3, max(num_0, num_1)
        else:
            return nums[0], max(num_0, num_1)
