class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        i = 0
        days = len(prices)
        profit = 0
        for j in range(1, days):
            if prices[j] > prices[i]:
                profit = max(prices[j] - prices[i], profit)
            else:
                i = j
        return profit


'''

1 2 3

20   30   40

20 30
20 40
30 40

10 9 8 5
nested loop ---> all possible combination generate ---> pick maximum---> O(n^2)
profit = 0
        days = len(prices)
        for i in range(days):
            for j in range(i+1, days):
                if prices[j] > prices[i]:
                    curr_profit = prices[j] - prices[i]
                    profit = max(curr_profit, profit)
        return profit

20

10 25 30 5 - - - -
10       5
9900  700
100 10000 0 700

smaller stock price ---> profit made with current price definetly greater than old stock price

'''