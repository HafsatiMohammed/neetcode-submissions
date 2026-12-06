class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profits = [0]
        for day, buy in enumerate(prices):
            for sell in prices[day+1:]: 
                profit = sell-buy 
                print(profit)
                if profit > 0:
                    profits.append(profit)
        return max(profits)
        

        

        