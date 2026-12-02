class BankAccount:
    def __init__(self, account_number, name, account_type, balance=0.0):
        self.account_number = account_number
        self.name = name
        self.account_type = account_type
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited ₹{amount:.2f}. New balance: ₹{self.balance:.2f}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive.")
        elif amount > self.balance:
            print(f"Insufficient balance! Available balance: ₹{self.balance:.2f}")
        else:
            self.balance -= amount
            print(f"Withdrew ₹{amount:.2f}. Remaining balance: ₹{self.balance:.2f}")

    def display(self):
        print("\n--- Account Details ---")
        print(f"Account Number : {self.account_number}")
        print(f"Account Holder : {self.name}")
        print(f"Account Type   : {self.account_type}")
        print(f"Current Balance: ₹{self.balance:.2f}")


print("--- Create New Bank Account ---")
acc_num = input("Enter Account Number: ")
acc_name = input("Enter Account Holder Name: ")
acc_type = input("Enter Account Type (Savings/Current): ")
initial_balance = float(input("Enter Initial Balance: "))

account = BankAccount(acc_num, acc_name, acc_type, initial_balance)

while True:
    print("\n--- Banking Operations ---")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Display Account Details")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        amt = float(input("Enter amount to deposit: "))
        account.deposit(amt)
    elif choice == "2":
        amt = float(input("Enter amount to withdraw: "))
        account.withdraw(amt)
    elif choice == "3":
        account.display()
    elif choice == "4":
        print("Thank you for banking with us. Exiting...")
        break
    else:
        print("Invalid choice! Please enter a number between 1 and 4.")
