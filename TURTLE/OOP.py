class BankAccount:
    def __init__(self,owner,balance):
        self.owner = owner
        self.balance = balance
        self.transactions = []

    def deposit(self,amount):
        if amount > 0:
         self.balance += amount
         self.transactions.append(amount)
        else:
             print("Invalid amount")

    def withdraw(self,amount):
        if amount < 0:
             print("Invalid amount")
        elif self.balance >= amount:
           self.balance -= amount
           self.transactions.append(-amount)
        else:
            print("Not enough")

    def show_info(self):
        print(f"Owner:{self.owner}\nBalance:{self.balance}$")

    def show_history(self):
        print(f"== {self.owner}'s Transaction History ==")
        for i in self.transactions:
            if i > 0:
             print(f"Deposit: {i}$")
            else:
             print(f"Withdrawal: {abs(i)}$")
        



account1 = BankAccount("Bill", 1000)
account2 = BankAccount("Alex", 500)

account1.deposit(200)
account2.withdraw(100)

account1.show_info()
account2.show_info()

account1.show_history()
account2.show_history()