class Student:
    
    Passing_marks = 33

    def __init__(self,student_name, roll_no,hindi ,english ,math ,science ,sst):
        self.student_name = student_name
        self.roll_no = roll_no
        self.hindi = hindi
        self.math = math
        self.english = english
        self.science = science
        self.sst = sst
        # self.Percentage = Local_variable_percentage = Student.percentage(hindi+english+math+science+sst)
        self.Percentage  = Student.percentage(hindi + english + math + science + sst)
        self.grade = Student.Grade(int(self.Percentage))

    def show(self):
        print("=" * 60)
        print(
              f"Student_name   :: {self.student_name}\n" 
              f"Roll no        :: {self.roll_no}\n"
              f"Hindi Marks    :: {self.hindi}\n"
              f"Math Marks     :: {self.math}\n"
              f"English Marks  :: {self.english}\n"
              f"Science Marks  :: {self.science}\n"
              f"SST marks      :: {self.sst}\n"
              f"Percentage     :: {self.Percentage}\n"
              f"Result is      :: {self.grade}"
              ) 
        print("=" * 60)

    @staticmethod
    def percentage(total):
        return total * 100 / 500
    
    @staticmethod
    def Grade(percent):

        if percent >=75 and percent <= 100:
            return 'Pass with A Grade'
        
        elif percent >=60 and percent < 75:
            return 'Pass with B Grade'
        
        elif percent >= Student.Passing_marks and percent < 60:
            return 'Pass with C Grade'
        
        else:
            return 'Fail'
        

    @classmethod
    def change_Passing_marks(cls,new_marks):
        cls.Passing_marks = new_marks 


class School:
        def __init__(self,school_name,):
            self.school_name = school_name
            self.students = []

        def add_student(self,new_student):
            self.students.append(new_student)
 
        def show(self):
            print("="*60)
            print(self.school_name)

            for i in self.students:
                i.show()   

obj =  Student("Aakash",101,89,78,67,90,67) 
obj2 = Student("Bharat",102,85,74,63,99,60) 
obj3 = Student("Abhay",103,80,71,64,90,30) 

print(Student.Passing_marks)
Student.change_Passing_marks(40)
print(Student.Passing_marks)
school_object = School("Delhi Public School")
school_object.add_student(obj)
school_object.add_student(obj2)
school_object.add_student(obj3)

school_object.show()   