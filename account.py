from account_base import Account

class BankAccount(Account):

    def deposite(self,amount):
        if amount <= 0:
            raise ValueError("Deposite amount must be positive")

        self._balance += amount
        print(f"deposite successfully completed")
        

    def withdraw(self,amount):

        if amount >= self._balance:
            raise ValueError("Insufficient Balance")
        if amount <= 0:
            raise ValueError("withdraw amount must be in postive") 
        
        self._balance -= amount
        print(f"successfully withdraw amount: {amount}")\
        

   
