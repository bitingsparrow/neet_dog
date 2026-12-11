
class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        len_cost = len(cost)
        optimized_cost_at_step = [0] * len_cost

        #the last two steps are the only steps that are already optimized as the problem allows us to take either 1 or 2 steps
        #last step
        step = len_cost - 1
        optimized_cost_at_step[step] = cost[step]
        #second to last step
        step = len_cost - 2
        optimized_cost_at_step[step] = cost[step]

        #the general formula to derive cost(n) is to compare whether cost(n -1) or cost(n -2) is better
        #cost(n) = min(cost(n - 1), cost(n - 2))

        for i in range(len_cost - 3, -1, -1):
            optimized_cost_at_step[i] = cost[i] + min(
                optimized_cost_at_step[i + 1], optimized_cost_at_step[i + 2])

        return min(optimized_cost_at_step[0], optimized_cost_at_step[1])
