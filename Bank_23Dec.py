from datetime import datetime
class Bank:
   bank_name = 'SBI'
   intrest_rate = 20

   @classmethod
   def changes(cls, new_interest):
      # print(cls.__name__)  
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
       self.amount = amount
       self.balance = self.balance + amount
       self.transaction.append(Transaction(self.account_no,types, amount, self.balance))
       print("Deposite Successfully")

    def withdraw(self, withdraw,types="withdraw"):
       self.withdr = withdraw
       if self.balance < withdraw:
          print("Insufficient Amonunt")
       else:
          self.balance = self.balance - withdraw
          self.transaction.append(Transaction(self.account_no,types, withdraw, self.balance))
          print("Withdraw Successfully")

    def show(self,acc_no=None):
       for i in self.transaction:
          if i.account_no == acc_no:
             i.show()
          elif acc_no =="ALL":
             i.show()

          else:
             print("Invalid")   
    
    @staticmethod
    def add_interest():
      for i in Account.all_account:
         h = i.balance * Bank.intrest_rate/100
         i.deposite(h,"Credit Intrest")

    @classmethod
    def show_all_transaction(cls):
        for i in Account.g_trans:
         print(i.account_no, "|", i.txn_type, "|", i.amount, "| Balance:", i.balance)

   
    def get_all_ac():
      for i in Account.all_account:
          i.show(acc_no="ALL")

      
bank = Bank()

acc1 = Account("Sarth", 101, 2000)
acc2 = Account("Ram" , 102 , 4000)
acc1.deposite(60)
acc2.deposite(50)
acc1.show(101)
acc2.show(102)
print(bank.intrest_rate)
Account.changes(10)
print(bank.intrest_rate)
Account.add_interest()
acc1.show(101)
acc2.show(102)
print("========================Showing all transaction==============================")
Account.get_all_ac()