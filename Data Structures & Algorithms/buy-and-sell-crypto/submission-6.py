class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        minprice = prices[0]
        for i in range(len(prices)):
            profit = max(profit, prices[i]-minprice)
            if prices[i] < minprice:
                minprice = prices[i]

        return profit
        
