class Account:
    def __init__(self, balance):
        self.balance = balance
    def deposit(self, x):
        sefl.balance += x 
class Savings(Account):
    def __init__(self, balance, rate):
        super().__init__(balance)
        self.rate = rate
    def apply_interest(self):
        self.balance += self.balance * self.rate // 100 
b, r = map(int, input().split())
s = Savings(b, r)
s.apply_interest()
print(s.balance)