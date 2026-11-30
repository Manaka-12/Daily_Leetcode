class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.discount = discount
        self.products = products
        self.prices = prices
        self.n = n
        self.itemdict = dict(zip(self.products,self.prices))
        self.count = 0
        
    def getBill(self, product: list[int], amount: list[int]) -> float:
        bill = 0
        for i in range(len(product)):
            bill += self.itemdict[product[i]] *amount[i]
        
        self.count += 1
        if self.count % self.n == 0:
            bill *=(100 - self.discount) / 100
        return bill

# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)