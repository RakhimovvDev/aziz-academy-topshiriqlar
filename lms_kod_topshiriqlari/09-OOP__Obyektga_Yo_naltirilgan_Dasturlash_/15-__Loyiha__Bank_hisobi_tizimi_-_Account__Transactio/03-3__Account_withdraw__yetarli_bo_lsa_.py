class Account:
    def __init__(self, balance):
        self.balance = balance
    def withdraw(self, x):
        if x <= self.balance:
            self.balance -= x 
            return "OK"
        return "Mablag' yetarli emas"
b, w = map(int, input().split())
a = Account(b)
print(a.withdraw(w))