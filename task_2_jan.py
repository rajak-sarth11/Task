# class BankAccount:
#     def withdraw(self, amount):
#         print(f"{amount} nikale gaye.")

# class SavingsAccount(BankAccount):
#     def withdraw(self, amount):
#         print(f"Savings se {amount} nikale gaye.")

# class FixedDepositAccount(BankAccount):
#     def withdraw(self, amount):
#         # LSP VIOLATION! 
#         # FD se withdraw nahi kar sakte, isliye error throw kar diya.
#         raise Exception("FD Account se paise nahi nikal sakte jab tak lock-in period hai!")

# # --- Problem kahan aayi? ---
# def nikal_lo_paisa(account_obj, amount):
#     # System ko lagta hai 'BankAccount' hai toh withdraw chal jayega
#     account_obj.withdraw(amount)

# acc1 = SavingsAccount()
# nikal_lo_paisa(acc1, 5000) # SUCCESS!

# acc2 = FixedDepositAccount()
# nikal_lo_paisa(acc2, 5000) # CRASH! Bank ka system band ho gaya.

#+++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++

#Interface Segregation principle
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