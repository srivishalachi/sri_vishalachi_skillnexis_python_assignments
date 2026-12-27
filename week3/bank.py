# Bank Account Class
# Create class with methods: deposit, withdraw, display balance

class banking:
    def __init__(self,account_holder,account_number,balance):
        self.account_holder = account_holder
        self.account_number = account_number
        self.balance  = balance
        print("....welcome to ABC Bank....")

    def deposit(self):
        deposit_amt = float(input("Enter amount to deposit : "))
        if deposit_amt > 0:
            self.balance += deposit_amt
            print("Amount desposited successfully...")
            print("Current Balance : ",self.balance)
        else:
            print("Invalid amount!!!")

    def withdraw(self):
        withdraw_amt = float(input("Enter amount to be withdrawn : "))
        if withdraw_amt > 0:
            if withdraw_amt <= self.balance:
                self.balance -= withdraw_amt
                print("Withdrawal successfull...")
                print("Current Balance : ",self.balance)
            else:
                print("Insufficient Balance!!")
        else:
            print("Invalid Amount!!")

    def display_balance(self):
        print("Account Holder:", self.account_holder)
        print("Account Number:", self.account_number)
        print("Current Balance:", self.balance)

account1 = banking("vishal",12345,5000.00)

def main():
    while True:
        print("1.Deposit\n2.Withdraw\n3.Display Balance\n4.Exit")
        choice = int(input("Enter Choice : "))
        match choice:
            case 1:
                account1.deposit()
            case 2:
                account1.withdraw()
            case 3:
                account1.display_balance()
            case 4:
                print("Exiting the program....")
                break
            case _:
                print("Invalid choice!!!")
main()