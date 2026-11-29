class Account:
    def __init__(self, balance = 0):
        self._balance = balance
    
    def deposit(self, x):
        self._balance += x 
        
    @property
    def balance(self):
        return self._balance
    
initial_balance, amount = map(int, input().split())
a = Account(initial_balance)
a.deposit(amount)
print(a.balance)