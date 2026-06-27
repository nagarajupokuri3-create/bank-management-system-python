class BankAccount :
    def __init__(self,account_number,holder_name,ifsc_code,branch,balance) :
        self.account_number = account_number
        self.holder_name = holder_name
        self.ifsc_code = ifsc_code
        self.branch = branch
        self.balance = balance

    def deposit(self,amount) :
        if amount > 0 :
            self.balance += amount
            print(f"{amount} deposited successfully ,The current balance is {self.balance}")

        else :
            print("Invalid amount entered ,Try again !")

    def withdraw(self,amount) :
        if amount <= 0 :
            print("Invalid withdrawl amount ")
        
        elif amount > self.balance :
            print("Insufficient balance")

        else :
            self.balance -= amount
            print(f"{amount} withdrawn successfully , The current balance is {self.balance}")

    def current_balance(self) :
        print(f"Current balance : {self.balance}")

    def display_details(self) :
        print("\n-------ACCOUNT DETAILS-------")
        print(f"Account_number : {self.account_number}")
        print(f"Holder_name : {self.holder_name}")
        print(f"IFSC_code : {self.ifsc_code}")
        print(f"Branch : {self.branch}")
        print(f"Balance : {self.balance}")

account1 = BankAccount(11524050481,"Nagaraju","BOB1666MRK","Markapur",balance = 7000)

while True :
    print("\n-----BANK MENU-----")
    print("1.deposit")
    print("2.withdraw")
    print("3.current balance")
    print("4.display details")
    print("5.Exit")

    choice = int(input("Enter your choice : "))

    if choice == 1 :
        amount = float(input("Enter deposit amount :"))
        account1.deposit(amount)

    elif choice == 2 :
        amount = float(input("Enter withdrawl amount :"))
        account1.withdraw(amount)

    elif choice == 3 :
        print(f"current balance : {account1.balance} ")

    elif choice == 4 :
        account1.display_details()

    elif choice == 5 :
        print("thank you for using bank statements....")

    else :
        print("Invalid choice enter,please try again")
        break
