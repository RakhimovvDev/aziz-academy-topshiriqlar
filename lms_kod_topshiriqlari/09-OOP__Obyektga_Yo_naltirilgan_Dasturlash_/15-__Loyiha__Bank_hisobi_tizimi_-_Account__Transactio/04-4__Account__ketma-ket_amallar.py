class Account:
    def __init__(self, balance):
        self.balance = balance
    def deposit(self, x):
        self.balance += x 
    def withdraw(self, x):
        if x <= self.balance:
            self.balance -= x 
b, d, w = map(int, input().split())
a = Account(b)
a.deposit(d)
a.withdraw(w)
print(a.balance)