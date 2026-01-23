from account  import BankAccount
from current_account import CurrentAccount
from menu import show_menu

name = input("Enter account holder name: ")
acc_type =  input("Account type (saving/current):").lower()

if acc_type == "current":
    account = CurrentAccount(name)
else:
    account = BankAccount(name)

while True:
    try:
        show_menu()
        choice = input("Enter you choice number: ")

        if choice == "1":
            amt = int(input("Enter amount to deposite: "))
            account.deposite(amt)

        elif choice == "2":
            amt = int(input("Enter amount to withdraw: "))
            account.withdraw(amt)


        elif choice == "3":
            print(f"Balance: {account.get_balance()}")
        
        elif choice == "4":
            print("thank you for using the bank app")
            break

        else: print("Invalid choice")
    
    except ValueError as e:
        print("Error: ",e)

    
    