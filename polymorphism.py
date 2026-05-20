# class Data():
#     # def add(self, a, b):
#     #     print(a+b)
#     # def add(self,a):
#     #     print(a)
#     def add(self,*awargs):
#         mul = 1
#         for i in awargs:
#             mul = mul*i
#         return mul
#
# s=Data()
# print(s.add(1,2,3,4,5))

#_______Over_riding_____________

class Data():
    def show(self):
        print("PArent")
class Info(Data):
    def sshow(self):
        print("child")
h = Info()
h.show()
