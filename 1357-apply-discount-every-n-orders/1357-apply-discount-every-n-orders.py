class Cashier(object):

    def __init__(self, n, discount, products, prices):
        """
        :type n: int
        :type discount: int
        :type products: List[int]
        :type prices: List[int]
        """
        self.n = n
        self.discount = discount
        self.product_price = {}
        for i in range(len(products)):
            self.product_price[products[i]] = prices[i]
        self.order_count = 0
        

    def getBill(self, product, amount):
        """
        :type product: List[int]
        :type amount: List[int]
        :rtype: float
        """
        bills = 0
        for i in range(len(product)):
            #self.product_price[product[i]] * amount[i]
            bills += self.product_price[product[i]] * amount[i]

        self.order_count += 1
        if  self.order_count % self.n == 0:
            discount_amount = bills * (self.discount / 100.0)
            bills = bills - discount_amount

        return bills


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)