from datetime import datetime
class Bank:
   bank_name = 'SBI'
   intrest_rate = 10

   @classmethod
   def changes(cls, new_interest):
      Bank.intrest_rate = new_interest

   @staticmethod
   def info():
      print("Welcome to SBI bank") 

class Transaction: 
    def __init__(self,account_no, txn_type, amount, balance):
        self.txn_type = txn_type
        self.amount = amount
        self.balance = balance
        self.account_no = account_no
        self.date = datetime.now()
    def show(self):
        print(self.date, "|" , self.account_no, "|", self.txn_type, "|", self.amount, "| Balance:", self.balance)

class Account(Bank):
    all_account = []  

    def __init__(self, name, account_no, balance):
      self.name = name 
      self.balance = balance
      self.account_no = account_no
      self.transaction = []
      Account.all_account.append(self)

    def deposite(self, amount,types="Deposit"):
       self.balance = self.balance + amount
       self.transaction.append(Transaction(self.account_no,types, amount, self.balance))
       if types == "Deposit":
         print("Deposite Successfully")
       else:
          print("Interest Credited")  

    def withdraw(self, withdraw,types="withdraw"):
       if self.balance < withdraw:
          print("Insufficient Amonunt")
       else:
          self.balance = self.balance - withdraw
          self.transaction.append(Transaction(self.account_no,types, withdraw, self.balance))
          print("Withdraw Successfully")

    def show(self):
       if not self.transaction:
          return
       for i in self.transaction:
               i.show()   
               
    @classmethod
    def add_interest(cls):
      for i in Account.all_account:
         h = i.balance * cls.intrest_rate/100
         i.deposite(h,"Credit Intrest")
   
    @staticmethod
    def get_all_account_transaction():
      for i in Account.all_account:
          i.show()
    
    @staticmethod
    def show_all_account():
       for i in Account.all_account:
         print(i.account_no, "|", i.name, "| Balance:", i.balance)
          
bank = Bank()
acc1 = Account("Sarth", 101, 2000)
acc2 = Account("Ram" , 102 , 4000)
acc3 = Account("Bharat",103, 5000)
Account.show_all_account()
acc1.add_interest()
Account.show_all_account()
