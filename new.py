# class Parent:
#     school_name = "Delhi Public School"
#     def show(self ,name, marks):
#         self.name = name
#         self.marks = marks
#         print(name, marks)
# class child(Parent):
#     school_name = "Indore public school"
#     pass
#
# ob = Parent()
# ch = child()
# ob.show("Sarth", 89)
# print(ch.school_name)
# ch.school_name = "Indore"
# print(ch.school_name)
# ch.show("Bharat", 90)
class Parent:
    name = "Delhi Public HR.sec School"
    @classmethod
    def show(cls, new_name):
        cls.name = new_name

class child(Parent):
    name = "Earth Academy"

Parent.show("Indore acedmy")
print(Parent.name)
print(child.name)
child.show("LAucky")
print(child.name)