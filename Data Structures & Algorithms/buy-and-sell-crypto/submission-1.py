class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        #if len(prices) == 1:
        #    return 0
        minbuy = None
        bestprofit = 0
        for price in prices:
            if minbuy == None or price < minbuy:
                minbuy = price
            profit = price - minbuy
            if profit > bestprofit:
                bestprofit = profit
        return bestprofit