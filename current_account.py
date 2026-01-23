from account_base import Account

class CurrentAccount(Account):
    def __init__(self,name,balance=0,over_draft=50000):
        super().__init__(name,balance)
        self.over_draft = over_draft
    
    def deposite(self,amount):
        if amount <= 0:
            raise ValueError("Deposite amount  must be positive")
        self._balance += amount
        print("successfully deposite")

    def withdraw(self,amount):
        if amount > self.get_balance() + self.over_draft:
            raise ValueError("overdraft limit exceeded")
        
        if amount <= 0:
            raise ValueError("withdraw amount  must be positive")

        self._balance -= amount
        print("Withdraw successfully (overdraft used)")
    
            