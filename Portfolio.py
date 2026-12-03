class Portfolio:
    def __init__(self, cash):
        self.cash = cash
        self.holdings = {}
        self.prices = {}

    def buy(self, symbol, price, amount):
        cost = price * amount
        if self.cash >= cost:
            self.cash -= price * amount
            if symbol in self.holdings:
                self.holdings[symbol] += amount
            else:
                self.holdings[symbol] = amount
            return True
        else:
            return False

    def sell(self, symbol, price, amount):
        if symbol in self.holdings and self.holdings[symbol] >= amount:
            self.cash += price * amount
            if symbol in self.holdings:
                self.holdings[symbol] -= amount
                if self.holdings[symbol] == 0:
                    del self.holdings[symbol]
            return True
        else:
            return False

    def total_value(self):
        total = self.cash
        for symbol, amount in self.holdings.items():
            if symbol in self.prices:
                total += self.prices[symbol] * amount
        return total

    def __str__(self):
        return f"Cash: {self.cash}, Holdings: {self.holdings}, Total Value: {self.total_value()}"



# ===== 下面是通关测试 =====
p = Portfolio(10000) # 初始资金 10000
p.prices = {'AAPL': 150, 'TSLA': 200}

print("--- 测试买入 ---")
p.buy('AAPL', 150, 10)  
p.buy('TSLA', 200, 100) 
p.buy('TSLA', 200, 5)   
print(p)  

print("\n--- 测试卖出 ---")
p.sell('AAPL', 160, 20) 
p.sell('AAPL', 160, 5)  
print(p)

print("\n--- 测试总资产 ---")
print("当前总资产:", p.total_value())