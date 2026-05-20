# # class data:
# #     @property
# #     def show(self):
# #         return "hi"
# #
# #     @name.setter
# #     def show(self, value):
# #         self._name = value
# #
# # ob = data()
# # print(ob.show)
#
# class data:
#     @property
#     def show(self):
#         return "hi"
#
#     @property
#     def name(self):
#         return self._name
#
#     @name.setter
#     def name(self, value):
#         self._name = value
#
#
# ob = data()
# ob.name = "Tom"
# print(ob.name)
# print(ob.show)

class a:
    def __p(self):
        print("hi")
class b(a):
    def i(self):
        print("bye")
ob = b()
ob.__p()