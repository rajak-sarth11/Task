# Task:
# Student class banao:
# protected variable _school_name = "ABC School"
# class variable total_students
# constructor jo name, roll store kare
# classmethod increase_count() jo har new student add hote time count badhaye
# staticmethod is_valid_roll(roll) → True return kare agar roll number positive ho
# display() method

class Student:
    __school_name = "Delhi public school"
    total_student = 100

    @classmethod
    def increase_count(cls):
        Student.total_student = Student.total_student + 1

    def __init__(self, name, role_no):
        self.name = name
        self.role_no = role_no
        Student.increase_count()


    @staticmethod
    def valid(role_no):
        if role_no > 0:
            return True
        else:
            return False

s = Student("Bhatrat",101)
print(Student.total_student)
print(Student.total_student)