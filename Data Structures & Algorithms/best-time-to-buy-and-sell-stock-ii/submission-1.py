class Solution:
    def maxProfit(self, prices: List[int]) -> int:


        max_ele = float('inf')
        total_profit = 0

        for i in prices:

            if i < max_ele:
                max_ele = i

            else:
                profit = i - max_ele
                total_profit+=profit
                max_ele = i
        
        return total_profit


        