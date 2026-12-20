class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if not prices or len(prices) == 1:
            return 0
        best_buy = prices[0]
        max_profit = 0
        for price in prices[1:]:
            if price < best_buy:
                best_buy = price
            else:
                max_profit = max(max_profit, price - best_buy)
        return max_profit

#check if empty, if so return 0
#else set the best buy at index 0
#init max profit
#itr thru prices from index 1+
#check if new price is cheaper
#set cheaper price to best buy
#else we get maxprofit to the best price difference for each comparison