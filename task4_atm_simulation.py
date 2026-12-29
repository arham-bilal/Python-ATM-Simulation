class ATM:
    def __init__(self):
        self.balance = 10000

    def check_balance(self):
        print("Current Balance:", self.balance)

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print("Deposit successful!")
        else:
            print("Invalid amount!")

    def withdraw(self, amount):
        if amount > 0 and amount <= self.balance:
            self.balance -= amount
            print("Withdrawal successful!")
        else:
            print("Invalid amount or insufficient balance!")


class Controller:
    def __init__(self):
        self.atm = ATM()

    def run(self):
        while True:
            print("\n1. Check Balance")
            print("2. Deposit Money")
            print("3. Withdraw Money")
            print("4. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                self.atm.check_balance()

            elif choice == "2":
                amount = float(input("Enter deposit amount: "))
                self.atm.deposit(amount)

            elif choice == "3":
                amount = float(input("Enter withdrawal amount: "))
                self.atm.withdraw(amount)

            elif choice == "4":
                print("Thank you for using ATM!")
                break

            else:
                print("Invalid choice! Try again.")


controller = Controller()
controller.run()
