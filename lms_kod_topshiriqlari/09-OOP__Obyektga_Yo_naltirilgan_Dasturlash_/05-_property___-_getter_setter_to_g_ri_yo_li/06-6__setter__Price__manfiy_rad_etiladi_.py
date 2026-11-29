class Product:
    def __init__(self, price=0):
        self._price = 0 
        self.price = price
        
    @property
    def price(self):
        return max(0, self._price)
    @price.setter
    def price(self, value):
        if value >= 0:
            self._price = value
        else:
            self._price = getattr(self, "_price", 0)

val = int(input())
p = Product()
p.price = val 
print(p.price)