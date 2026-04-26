class BankAccount:
    # Constructor
    def __init__(self, account_number, balance=0):
        self.account_number = account_number
        self.balance = balance

    # Method to deposit money
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited: {amount}")
        else:
            print("Invalid deposit amount")

    # Method to withdraw money
    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient balance")
        elif amount <= 0:
            print("Invalid withdrawal amount")
        else:
            self.balance -= amount
            print(f"Withdrawn: {amount}")

    # Method to check balance
    def check_balance(self):
        print(f"Current Balance: {self.balance}")


# Create object
acc1 = BankAccount(12345, 1000)

# Perform operations
acc1.check_balance()
acc1.deposit(500)
acc1.withdraw(300)
acc1.check_balance()

#  -----ouyput-----
# Current Balance: 1000
# Deposited: 500
# Withdrawn: 300
# Current Balance: 1200