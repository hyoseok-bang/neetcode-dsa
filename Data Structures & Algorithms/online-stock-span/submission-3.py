class StockSpanner:

    def __init__(self):
        self.prices = []

    def next(self, price: int) -> int:
        # if not self.prices:
        #     self.prices.append((price, 1))
        #     return 1
        span = 0
        if self.prices and self.prices[-1][0] <= price:
            while self.prices and self.prices[-1][0] <= price:
                span += self.prices.pop()[-1]
            span += 1
            self.prices.append((price, span))
            return span
        else:
            self.prices.append((price, 1))
            return 1


# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)