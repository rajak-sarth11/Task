# class School:
#     school_name = "Delhi public school"
#
#     def __init__(self, name, marks):
#         self.marks = marks
#         self.name = name
#
#     # def setter(self, new_name):
#     #     print(f"Marks of {self.name} is {self.marks}")
#
#     def show(self):
#         print(f"Marks of {self.name} is {self.marks} {self.school_name}")
#
#     @classmethod
#     def class_method(cls, new):
#         cls.school_name = new
#
# obj = School("Ram", 77)
# obj = School("Rakesh", 89)
# # #o   = School("Kshev", 89)
# # print(obj.marks)
# # print(obj.name)
# # print(School.school_name)
# # obj.show()
# # obj.name = "shyam"
# # obj.show()
# # School.school_name = "PPHS"
# # print(obj.school_name)
# # print(o.school_name)
# School.class_method("PPHS")
# print(obj.school_name)
# print(obj.show())
#===========================================================
# class A:
#     a = "Ramesh"
#     @classmethod
#     def set(cls,new):
#         cls.a = new
# ob = A()
# jb = A()
# print(A.a)
# A.set("Rakesh")
# print(A.a)
#===============================================================
# class A:
#      f = "A"
# ob = A()
# print(A.f)
# A.f = "B"
# print(A.f)

#++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
# --> Task <---
#Class → BankAccount
#Private attribute:
#__balance
#Methods:
#deposit(amount)
#withdraw(amount)
#get_balance()

class BankAccount:
    __balance = 200

    #deposite
    def deposite(self, depo):
        self.depo = depo
        self.__balance = self.__balance + self.depo
    #withdraw
    def withdraw(self, withdraw):
        self.withdraw = withdraw
        self.__balance = self.__balance - self.withdraw

    def show(self):
        print(self.__balance)

ob = BankAccount()
ob.show()
ob.deposite(100)
ob.show()
ob.withdraw(200)
ob.show()