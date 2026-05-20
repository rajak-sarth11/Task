class School:
    School_name = "Delhi Public School"
    pass_marks = 33
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    staticmethod
    def percentage(marks):
        return marks

    def show(self):
        print(f"Name of Student is {self.name} and its marks and percentage are {self.marks} {School.percentage(self.marks)} " )

s1 = School("Bharat", 70)
s1.show()
