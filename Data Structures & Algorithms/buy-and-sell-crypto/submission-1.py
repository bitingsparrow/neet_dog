class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_in_segments = []
        max_profit_at_index = []
        for i in range(len(prices)):
            max_in_segments.append(max(prices[i:]))

        for i, price in enumerate(prices):
            max_profit_at_index.append(max_in_segments[i] - price)

        return max(max_profit_at_index)
