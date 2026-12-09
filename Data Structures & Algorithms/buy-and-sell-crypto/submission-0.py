class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_in_segments = []
        max_profit_at_index = []
        for i in range(len(prices)):
            max_in_segments.append(max(prices[i:]))

        for i, price in enumerate(prices):
            profit_in_segment = []
            for j in range(i, len(max_in_segments)):
                profit_in_segment.append(max_in_segments[j] - price)
            max_profit_at_index.append(max(profit_in_segment))

        return max(max_profit_at_index)
