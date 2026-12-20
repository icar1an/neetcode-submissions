class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        for idx, price in enumerate(prices):
            profit = max(profit, max(prices[idx:])-price)

        return profit
        
