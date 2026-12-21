class Account:
    def __init__(self, balance):
        self.balance = balance
        self.history = []
    def deposit(self, x):
        self.balance += x 
        self.history.append(x)
b = int(input())
deps = list(map(int, input().split()))
a = Account(b)
for d in deps:
    a.deposit(d)
print(len(a.history), a.balance)