from abc import ABC, abstractmethod
from datetime import datetime

class Account(ABC):

    def __init__(self,account_no, balance):
        self.account_no = account_no
        self.balance = balance
        self.transaction = []

    def deposit(self,amount):
        if amount > 0:
            self.balance = self.balance + amount
            t = Transaction("DEPOSIT", amount, self.balance)
            self.transaction.append(t)
            print(f"Amount Deposited") 
    
        else:
            print("Invalid Amount")

    def show_transactions(self):
        print("Account No ::", self.account_no)
        print("Balance    ::", self.balance)

        if not self.transaction:
            print("No transactions yet")
            return

        for t in self.transaction:
            t.show()        

    @abstractmethod
    def withdraw(self):
        pass
    
    #getter method
    def get_balance(self):
        return self.balance
    
class Transaction:
    def __init__(self, txn_type, amount, balance_after):
        self.txn_type = txn_type     # "DEPOSIT" / "WITHDRAW"
        self.amount = amount
        self.balance_after = balance_after
        self.time = datetime.now()

    def show(self):
        print(self.time, "|", self.txn_type, "|", self.amount, "| Balance:", self.balance_after)    
    
class Saving_account(Account):
     
    def __init__(self, account_no, balance, min_balance = 100): 
        self.min_balance = min_balance
        super().__init__(account_no, balance)

    def withdraw(self,amount):
        if self.balance - amount >= self.min_balance:
            self.balance = self.balance - amount
            t = Transaction("Withdraw", amount, self.balance)
            self.transaction.append(t)
            print("Amount Withdraw")
        else:
            print("Insufficient Amount")

# class Current_account(Account):
#     def __init__(self, account_no, balance, min_balance = 0): 
#         self.min_balance = min_balance
#         super().__init__(account_no, balance)

#     def withdraw(self,amount):
        
#         if amount <= 0:   
#            print("Invalid Amount")
#            return
#         if self.balance - amount >= self.min_balance:
#             self.balance = self.balance - amount
#             t = Transaction("Withdraw",amount, self.balance)
#             self.transaction.append(t)
#             print("Amount Withdraw")
#         else:
#             print("Insufficient Amount")
 
   
class Customer:

    def __init__(self,customer_id, name):
        self.customer_id = customer_id
        self.name = name
        self.account = []


    def Add_account(self,account):
        self.account.append(account)

  
    def show(self):
        print('='*30)
        print("Name       ::",self.name)
        for i in self.account:
           print(f"Account no :: {i.account_no} \nBalance    :: {i.balance}")
        print('='*30)


    def Deposite_money(self, account_no, amount):
        if amount <= 0:   
           print("Invalid Amount")
           return 
        
        for i in self.account:
            if i.account_no == account_no:
                i.deposit(amount)
                return 
        print("Account is not found")     


    def withdraw_money(self, account_no, amount):
        if amount <= 0:   
           print("Invalid Amount")
           return 
        
        for i in self.account:
            if i.account_no == account_no:
               i.withdraw(amount)
               return  

        print("Account is not found")      

    def show_transaction(self, acc_no):
        for acc in self.account:
            if acc.account_no == acc_no:
                print("Customer Name ::", self.name)
                acc.show_transactions() 
                return
        print("Account not found")



# BASIC FEATURES (must-have)

# 1.Create Account
# Saving / Current choose karna
# Initial balance set karna

# 2️.Deposit Money
# Amount > 0 validation
# Transaction success message

# 3️.Withdraw Money
# Saving → minimum balance rule
# Current → overdraft limit rule

# 4️.Check Balance
# get_balance() method




#Creating Customer
cus1 = Customer(1, "Sarth")
cus2 = Customer(2, "Rama")
cus3 = Customer(3, "Ayush")

#Saving account information
Sa1 = Saving_account(cus1,101, 12000)
Sa2 = Saving_account(102, 13000)
Sa3 = Saving_account(103, 14000)

#Adding customer into list so that we can fect data with the help of object
cus1.Add_account(Sa1)
cus2.Add_account(Sa2)
cus3.Add_account(Sa3)

#show Data
cus1.show()
cus2.show()
cus3.show()

#deposite
Sa1.deposit(200)
cus1.show()
cus1.Deposite_money(101,200)
cus1.withdraw_money(101,20)
# cus1.withdraw_money(101,-8)
# cus1.withdraw_money(109,20)
cus2.show()
cus2.Deposite_money(102,300)
cus2.show()
cus2.show_transaction(102)



