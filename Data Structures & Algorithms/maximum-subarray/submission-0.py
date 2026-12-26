class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        max_running = nums[0]
        max_overall = max_running

        for i in range(1, len(nums)):
            if nums[i] <= max_running < 0:
                continue
            elif max_running <= nums[i] <= 0:
                max_running = nums[i]
            elif max_running < 0 <= nums[i]:
                max_running = nums[i]
            else:
                # nums[i] <= 0 <= maxsa
                # 0 < nums[i], maxsa
                max_running += nums[i]

            if max_running > max_overall:
                max_overall = max_running

        return max_overall
