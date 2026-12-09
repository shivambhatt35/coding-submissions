class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        buy = prices[0]
        max_profit = 0

        for i in prices:

            profit = i - buy

            if profit > 0:
                max_profit = max(profit, max_profit)
            
            buy = min(buy, i)

        return max_profit
        