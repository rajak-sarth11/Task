# Attributes:
# name
# marks
# Static method:
# validate_marks(marks) → return True if 0–100 else False
# Class method:
# from_string("Amit,90")
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def show(self):
        print(f"{self.name} marks is {self.marks} out of 500 ")

    @staticmethod
    def validate_marks(marks):
        return (marks > 0) and (marks < 100)

class Teacher(Student):
    def data(self, data):
        marks = data
        d = self.validate_marks(marks)
        return d
a=Teacher("Rakesh",99)
print(a.data(100))


# s = Student("Rakesh", 200)
# print(s.show())
# print(Student.validate_marks(20))
