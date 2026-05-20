# lis = []
# class Data:
#     def __init__(self, name, salary):
#         self.name = name
#         self.salary = salary
#
#     def show(self):
#         print(self.name)
#         print(self.salary)
#
#     def save(self):
#         lis.append(self)
#
#     @classmethod
#     def show(cls):
#         for i in lis:
#             print(i.name,i.salary)
#
#
#
# E1 = Data("Sarth",9000)
# # E2 = Data("Bhart",6000)
# # E3 = Data("Ram",6000)
# # E4 = Data("karan",6000)
# # E5 = Data("abhay",6000)
#
#
# E1.save()
# # E2.add()
# # E3.add()
# # E4.add()
# # E5.add()
# print(lis)
#
# Data.show()

a =10
print(a.id())
a = 30

a = 10
print(id(a))  # ✅ correct
a = 30
print(id(a))  # ✅ correct
