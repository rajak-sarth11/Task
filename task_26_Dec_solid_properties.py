#What is solid properties ?


#Property 1: Single responsibility principle :
#matlab ek class sirf ek chej ki hi responsibility le and future me Student_data change krna ho to
#puri class ko change nahe krna padega sirf ek class hi change krni padegi 
class Teacher:
    def Teacher_data(self):
        print("Data of teacher")

    def Student_data(self):
        print("Data of Student")
#ye chej nahe honi chae ek class sirf ek chej kare 
class Teacher:
    def Teacher_data(self):
        print("Data of teacher")
class Student:
    def Student_data(self):
        print("Data of Student")   
#ek class ek responsibility ke lea responsible ho                      

#Property 2: Open closed principle 
#matlab code esa likho ki agr future me ko chej add 
#krni ho to ho jae open for extension matlab nae (property)chej add karo purani code rewrite mt karo
#jese is example me deekte hai 
class Payment:
    def pay(self,type):
        if type == "UPI":
            print("Payed by UPI")
        elif type == "Net Banking":
            print("Payed by Net Banking")
        else:
            print("Invalid payment type")
#ab agr muje naya payument add krna hai to ek naya elif lagana padega to purane code me modification krna padega
#
#Instead of this creating multiple classed do this 
class UPI_payment:
    def pay(self):
        print("UPI")

class Net_banking_payment:
    def pay(self):
        print("Net_banking")

class Cash_payment:
    def pay(self):
        print("Cash")


#property 3:Liskov Substitution principle   

class BankAccount:
    def withdraw(self, amount):
        print("Money withdrawn")


class FixedDepositAccount(BankAccount):
    def withdraw(self, amount):
        raise Exception("FD se withdraw nahi hota")      

def process(account: BankAccount):
    account.withdraw(1000)

process(FixedDepositAccount()) 

obj = FixedDepositAccount()
obj.withdraw()


#__________________________correct____________________________


class BankAccount:
    pass


class WithdrawableAccount(BankAccount):
    def withdraw(self, amount):
        print("Money withdrawn")

class SavingsAccount(WithdrawableAccount):
    pass

class FixedDepositAccount(BankAccount):
    pass        

obj = FixedDepositAccount()
obj.withdraw()

# Parent bolta hai: withdraw possible
# Child bolta hai: withdraw not allowed                   

#property4..Interface Segregation principle


# Interface Segregation Principle (ISP) ki sabse aasan definition yeh hai:

# “Kisi bhi class ko wo methods implement karne ke liye majboor mat karo
# jo uske kaam ke nahi hain.”

# Ya aur simple 👇

# “Ek badi interface ki jagah chhoti-chhoti interfaces banao.”
#chek solid 4th principle
class Library:
    def __init__(self):
      pass
    
    def read_only(self):
       pass

    def issued_book(self):
       pass

    def returned_book(self):
       pass

class Student(Library):
   pass

class Teacher(Library):
   pass


class Teacher_library:
   def __init__(self):
      pass
    
   def read_only(self):
       pass

class Student_library:
    def __init__(self):
      pass

    def issued_book(self):
       pass

    def returned_book(self):
       pass