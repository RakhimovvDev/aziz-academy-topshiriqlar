class Account:
    def __init__(self, balance):
        self.balance = balance
    def add_interest(self, rate):
        self.balance += self.balance * rate // 100
b, r = map(int, input().split())
a = Account(b)
a.add_interest(r)
print(a.balance)