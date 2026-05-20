from datetime import datetime

class Bank:
    bank_name = "SBI"
    interest_rate = 4.0   # %

    @classmethod
    def change_interest(cls, new_rate):
        Bank.interest_rate = new_rate

    @staticmethod
    def bank_info():
        print("Welcome to SBI Bank")


class Transaction:
    def __init__(self, txn_type, amount, balance):
        self.txn_type = txn_type
        self.amount = amount
        self.balance = balance
        self.time = datetime.now()

    def show(self):
        print(self.time, "|", self.txn_type, "|", self.amount, "| Balance:", self.balance)

class Account(Bank):

    def __init__(self, acc_no, balance):
        self.acc_no = acc_no
        self.balance = balance
        self.transactions = []

    # instance method
    def deposit(self, amount):
        if amount <= 0:
            print("Invalid Amount")
            return

        self.balance += amount
        self.transactions.append(Transaction("DEPOSIT", amount, self.balance))
        print("Deposit Successful")

    # instance method
    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid Amount")
            return

        if self.balance >= amount:
            self.balance -= amount
            self.transactions.append(Transaction("WITHDRAW", amount, self.balance))
            print("Withdraw Successful")
        else:
            print("Insufficient Balance")

    # instance method
    def add_interest(self):
        interest = (self.balance * Bank.interest_rate) / 100
        self.balance += interest
        self.transactions.append(Transaction("INTEREST", interest, self.balance))
        print("Interest Added")

    def show_balance(self):
        print("Account No:", self.acc_no)
        print("Balance   :", self.balance)

    def show_transactions(self):
        print("\nTransaction History for Account:", self.acc_no)
        if not self.transactions:
            print("No transactions")
            return

        for t in self.transactions:
            t.show()



Bank.bank_info()

acc1 = Account(101, 10000)
acc2 = Account(102, 5000)

acc1.deposit(2000)
acc1.withdraw(1500)
acc1.add_interest()

acc2.deposit(1000)
acc2.withdraw(3000)

acc1.show_balance()
acc1.show_transactions()

acc2.show_balance()
acc2.show_transactions()
