class BankAccount():

    def __init__(self,name,balance=0):
        self.name = name
        self.__balance = balance


    def deposite(self,amount):
        if amount > 0:
            self.__balance += amount
            print(f"deposite successfully completed")
        else:
            print(f"Invalid input")

    def withdraw(self,amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print(f"successfully withdraw amount: {amount}")\
        
        else: print(f"Insufficient Balance")

    def get_balance(self):
        return self.__balance

