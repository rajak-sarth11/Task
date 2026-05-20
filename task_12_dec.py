# class Student:
#     def __init__(self): # name=None,age=None):
#         self.name = input("Enter a number")
#         self.age = int(input("Enter a age "))
#
#     def show(self):
#         print(self.name, self.age)
#
#
#     @staticmethod
#     def data():
#         print()
#
#
# obj = Student()
# # obj.name = "Sarth"
# # obj.age = 22
# obj.show()

#______________MRO_____
# _________
class A:
    def show(self):
        return "Class A"

class B(A):
    def show(self):
        return "class B"

class C(A):
     def show(self):
         return "class C"

class D(B):
    # def show(self):
    #     return "class D"
    pass
class E(B):
    # def show(self):
    #     return "class E"
    pass

class F(C):
    def show(self):
        return "class F"

class G(C):
    def show(self):
        return "class G"

class H(D,E,F,G):
    # def show(self):
    #     return "class H"
    pass

ob = H()
print(ob.show())
print(H.mro())



