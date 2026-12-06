prices = [10, 20, 30, 40, 20, 30]


def get_max_price(prices):
    min_price = prices[0]
    max_profit = 0
    for Sprice in prices:
        if Sprice > min_price:
            profit = Sprice - min_price
            print("profit:", Sprice, min_price, profit)
            max_profit = max(max_profit, profit)
    return max_profit

print("get_max_price(prices):", get_max_price(prices))