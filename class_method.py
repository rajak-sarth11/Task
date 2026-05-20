class Student:
    total_student = 0
    school_name = "Delhi School"

    def __init__(self,name,roll_no):

        self.name = name
        self.roll_no = roll_no
        Student.count()

    def show(self):
        print(f"The name of student is {self.name} and roll_no is {self.roll_no}")  
          
    
    @classmethod
    def count(cls):
        cls.total_student = cls.total_student + 1

    @classmethod
    def name(cls):
        print(cls.school_name)    
    @classmethod
    def change_name(cls, new_name):
        cls.school_name = new_name

class Teacher(Student):
    school_name = "Indore public School"


obj = Student("Bharat",20251)
obj.show()
print(Student.total_student)
Teacher.name()
Student.change_name("New School")
Student.name()