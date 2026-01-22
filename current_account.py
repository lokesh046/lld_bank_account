from account import BankAccount

class CurrentAccount(BankAccount):
    def __init__(self,name,balance=0,over_draft=50000):
        super().__init__(name,balance)
        self.over_draft = over_draft

    def withdraw(self,amount):
        if amount <= self.get_balance() + self.over_draft:

            self._BankAccount__balance -= amount
            print("Withdraw successfully (overdraft used)")
        
        else:
            print("overdraft limit exceeded")
            