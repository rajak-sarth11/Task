class marks:
    passing_marks = 33
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def show(self):
        print("Student name  ", self.name)
        print("Student marks ", self.marks)
        print("Passing marks ", marks.passing_marks )

    @classmethod
    def change(cls,new):
        cls.passing_marks = new
        print(cls.__name__)  
class Student(marks):
    pass



obj1 = Student("Sarth", 98)
print("Before Change")
obj1.show()
marks.change(20)
print("After Change")
obj1.show()
