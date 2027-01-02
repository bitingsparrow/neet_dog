class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        next_warmer_day_in = [- 1 for _ in temperatures]

        temp_deque = deque([0])
        for i in range(1, len(temperatures)):
            while temp_deque and temperatures[i] > temperatures[temp_deque[-1]]:
                idx = temp_deque.pop()
                next_warmer_day_in[idx] = i - idx
            temp_deque.append(i)

        while temp_deque:
            idx = temp_deque.pop()
            next_warmer_day_in[idx] = 0

        return next_warmer_day_in
