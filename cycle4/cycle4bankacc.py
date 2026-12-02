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
        print(f"\n--- Account Details ---")
        print(f"Account Number : {self.account_number}")
        print(f"Account Holder : {self.name}")
        print(f"Account Type   : {self.account_type}")
        print(f"Current Balance: ₹{self.balance:.2f}\n")


account = BankAccount("10012345", "Ananya Nair", "Savings", 5000.0)
account.display()

account.deposit(1500.0)
account.withdraw(2000.0)
account.withdraw(6000.0)  
