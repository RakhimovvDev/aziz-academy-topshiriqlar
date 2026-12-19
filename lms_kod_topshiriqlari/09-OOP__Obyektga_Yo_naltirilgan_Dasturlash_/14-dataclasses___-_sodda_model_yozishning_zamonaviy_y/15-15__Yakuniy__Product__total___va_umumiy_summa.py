from dataclasses import dataclass 
@dataclass
class Product:
    name: str 
    price: int
    qty: int 
    def total(self):
        return self.price * self.qty
prices = list(map(int, input().split()))
qtys = list(map(int, input().split()))
products = [Product("p", prices[i], qtys[i]) for i in range(len(prices))]
print(sum(p.total() for p in products))