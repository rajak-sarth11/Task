#Duck Typing
# class Student:
#     def Data(self):
#         print("Data of Student")
#
# class Teacher:
#     def Data(self):
#         print("Data of Teacher")
#
# def Show(obj):
#     obj.Data()
#
#
# Show(Student())

#==================================

# method and variable access
# class Parent:
#     a = "Sarth"
#     def See(self, a, b):
#         print(a, b)
#     def hello(self):
#         print("KAvi")
# class Child(Parent):
#     def show(self):
#         print("HWllo")
#     Parent().hello()
#
# ob = Child()
# ob.show()
# ob.See(1, 2)

# Super'

#super() is used to call parent class methods and constructors while following MRO.

class Student:
    city = "Delhi"
    def __init__(self,a,b):
        self.a = a
        self.b = b
        print(a, b)

    def Info(self):
        print("Hello")

class Teacher(Student):
    def Data(self, x, y, z):
        self.Info()
        super().Info()
        # print(super().city)
        # print(Student.city)
        # super().__init__(
        print("HI")

        super().Info()

ob = Teacher(100,200)
ob.Data()

