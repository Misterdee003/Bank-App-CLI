class BankAccount:
    def __init__(self, account_number, account_name, balance =0):
        self.account_number = account_number
        self.account_name = account_name
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            print("Amount deposited must be greater than 0")
        else:
            self.balance += amount
            print(f"{amount} successfully deposited| New Balance: {self.balance}")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"{amount} successfully withdrawn|New Balance: {self.balance} ")
        else:
            print("insufficient balance")

    def check_balance(self):
        print(f"Account Balance for {self.account_name} is {self.balance}")
accounts = {
    "001": BankAccount("001", "Divine", 9000),
    "002": BankAccount("002", "Osose", 5000)
}

def main():
    while True:
        print("=======BANK APP ============")
        print("1. Deposit")
        print("2. Withdraw")
        print("3. Check Balance")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "4":
            print("Goodbye, thanks for using")
            break

        acc_number = input("Enter your account number: ")
        account = accounts.get(acc_number)
        if not account:
            print("Account not found")
            continue

        if choice == "1":
           amount =  int(input("Enter amount to deposit: "))
           account.deposit(amount)

        elif choice == "2":
            amount = int(input("Enter Amount to withdraw: "))
            account.withdraw(amount)

        elif choice == "3":
            account.check_balance()
        else:
            print("Invalid choice, please try again")


if __name__ == "__main__":
    main()
