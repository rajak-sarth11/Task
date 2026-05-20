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

class Current_account(Account):
    def __init__(self, account_no, balance, min_balance = 0): 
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

    # def show(self):
    #     for i in self.account:
    #         print(i.account_no, i.balance)
                    


#bank = Bank("SBI")

cust1 = Customer(1, "Sarth")
cust2 = Customer(2, "Bharat")
cust3 = Customer(3,"Raj")


#saving accoiunt
acc1 = Saving_account(101, 5000)
acc2 = Saving_account(102, 3000)

#current account

acc3 = Current_account(103,6000)
acc3.get_balance





#current account

cust1.Add_account(acc1)
cust2.Add_account(acc2)


#bank.add_customer(cust1)

acc1.deposite(1000)
acc1.withdraw(2000)


# cust1.show()
#cust1.show_accounts()   
# obj_current = Current_account()
# obj_current.withdraw(200)