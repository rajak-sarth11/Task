from abc import ABC , abstractmethod

class parent(ABC):

    def __init__(self, name):
        self.name = name 
        print("Parent called")

    @abstractmethod
    def get_role(self):
        pass

    @abstractmethod
    def get_details(self):
        pass

 
class student(parent):

    total_student = 1
    school_name = "Delhi public School"

    def __init__(self,name,role):
        super().__init__(name)
        self.role = role
        student.increment()
    
    def get_role(self):
        print(self.name)

    def get_details(self):
        print(f"Name : {self.name} , Roll no :: {self.role}, School name :: {student.school_name}")

    @classmethod
    def increment(cls):
        cls.total_student = cls.total_student + 1

    @staticmethod
    def school():
        print("Timing of school is 7AM to 2PM")

    

obj = student("Sarth",101)
obj.get_role()
obj.get_details()
print(student.total_student)