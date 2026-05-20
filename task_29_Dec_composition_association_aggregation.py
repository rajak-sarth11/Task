#Composition 
# 3️⃣ Composition

# Definition:

# Ek class doosri class ka object khud create karti hai aur dono ka life-cycle dependent hota hai.

# Example: House ke andar Rooms hain; House delete hua → Rooms bhi delete
# class School:
#     def __init__(self, id, name):
#         self.id = id
#         self.name = name

#     def school_show(self):
#         print(f"Name of School is {self.name} and id is {self.id}",self.id)

# class Student:
#     def __init__(self, name, id, marks):
#         self.name = name 
#         self.id = id
#         self.marks = marks
#         self.obj = School(self.id, self.name)

#     def student_show(self):
#         print("Marks is ", self.marks)
#         self.obj.school_show()

# obj1 = Student("Sarth", 101, 89)
# obj1.student_show()




# Aggregation
# 2️⃣ Aggregation

# Definition:

# Ek class doosri class ka reference rakhti hai, lekin dono independent hain.

# Example: School ke paas Students hain, par Student school ke bina bhi exist kar sakta hai
# class School:
#     def __init__(self, id, name):
#         self.id = id
#         self.name = name

#     def school_show(self):
#         print(f"Name of School is {self.name} and id is {self.id}",self.id)

# class Student:
#     def __init__(self,obj_school, marks):
#         self.marks = marks
#         self.obj_School = obj_school
        

#     def student_show(self):
#         print("Marks is ", self.marks)
#         self.obj_School.school_show()     


# obj = School(101,"Sarth")
# c = Student(obj, 89)
# c.student_show()

#Association
# 1️⃣ Association

# Definition:

# Ek class doosri class ko bas use kar rahi hai, ownership nahi.

# Example: Teacher padhata hai Student ko (Teacher aur Student alag exist kar sakte hain)
class School:
    def __init__(self, id, name):
        self.id = id
        self.name = name
   
    def school_show(self):
        print(f"Name of student is {self.name} and id is {self.id}") 

class Student:
    def __init__(self, marks ):
        self.marks = marks

    def student_show(self,obj):
        obj.school_show()
        print(f"Marks is {self.marks} ")
           

obj = School(101,"Sarth")
S = Student(90)
S.student_show(obj)

