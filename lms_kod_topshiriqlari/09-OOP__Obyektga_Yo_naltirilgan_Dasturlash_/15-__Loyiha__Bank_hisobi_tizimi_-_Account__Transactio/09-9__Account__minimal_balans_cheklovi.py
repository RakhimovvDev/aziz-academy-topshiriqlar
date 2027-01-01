class Account:
    MIN = 100
    def __init__(self, balance):
        self.balance = balance
    def withdraw(self, x):
        if self.balance - x >= Account.MIN:
            self.balance -= x 
            return "OK"
        return "Rad etildi"
b, w = map(int, input().split())
a = Account(b)
print(a.withdraw(w), a.balance)