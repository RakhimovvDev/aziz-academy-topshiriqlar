class Account:
    def __init__(self, balance):
        self.balance = balance
    def transfer(self, other, amount):
        if amount <= self.balance:
            self.balance -= amount
            other.balance += amount
ab, bb, amt = map(int, input().split())
a = Account(ab)
b = Account(bb)
a.transfer(b, amt)
print(a.balance, b.balance)