from abc import ABC, abstractmethod

class Account(ABC):

    def __init__(self,account_no, balance):
        self.account_no = account_no
        self.balance = balance

    def deposite(self,amount):
        if amount > 0:
            self.balance = self.balance + amount
            print(f"Amount Deposited") 
    
        else:
            print("Invalid Amount")

    @abstractmethod
    def withdraw(self):
        pass
    
    #getter method
    def get_balance(self):
        return self.balance
    
class Saving_account(Account):
     
    def __init__(self, account_no, balance, min_balance = 100): 
        self.min_balance = min_balance
        super().__init__(account_no, balance)

    def withdraw(self,amount):
        if self.balance - amount > self.min_balance:
            self.balance = self.balance - amount
            print("Amount Withdraw")
        else:
            print("Insufficient Amount")
  
class Customer:

    def __init__(self,customer_id, name):
        self.customer_id = customer_id
        self.name = name
        self.account = []

    def Add_account(self,account):
        self.account.append(account)

    def show(self):
         print(self.name)
         for i in self.account:
            print(i.account_no,i.balance)
    
    def Depo(self, account_no, amount):
        for i in self.account:
            if i.account_no == account_no:
                i.deposite(amount)
            else:
                pass  

    def withdr(self, account_no, amount):
        for i in self.account:
            if i.account_no == account_no:
                i.withdraw(amount)
            else:
                pass          
            
#Creating Customer
cus1 = Customer(1, "Sarth")
cus2 = Customer(2, "Rama")
cus3 = Customer(3, "Ayush")

#Saving account information
Sa1 = Saving_account(101, 12000)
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
Sa1.deposite(200)
cus1.show()
cus1.Depo(101,200)
cus1.withdr(101,20)

cus1.show()



