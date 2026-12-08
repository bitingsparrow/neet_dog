class Solution:
    def climbStairs(self, n: int) -> int:
        num_steps = []
        num_steps.append(1)
        num_steps.append(2)

        #for any given step
        #all the ways your 1 step ahead predecessor can get to the top + 
        #all the ways your 2 step ahead predecessor can get to the top

        # steps(n) = steps(n - 1) + steps(n - 2)
        for i in range (2, n):
            num_steps.append(num_steps[i - 1] + num_steps[i - 2])
        return num_steps[n - 1]