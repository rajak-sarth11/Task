class parent:
    marks = 33

    def __init__(self, name, marks):

        self.name = name 
        self.marks = marks
        self.grade = parent.validate(marks)

    def show(self):
        print(f"Marks of {self.name} is {self.marks} and its grade is {self.grade}")

    @classmethod
    def change_marks(cls,new_marks):
        cls.marks = new_marks


    @staticmethod
    def validate(marks):
        if marks >= parent.marks and marks <= 60:
            return 'C'

        elif marks >=60 and marks <=75:
            return 'B'        
        
        elif marks >= 75 and marks <= 100:
            return 'A'
        
        else:
            return 'Fail'
        
    def update_marks(self,new_mark):
        self.marks = new_mark
        print(f"{self.name} MArk updated")


class Child(parent): 
        pass   


obj  = parent("sarth" , 70)
obj2 = parent("Bharat", 30) 
obj.change_marks(100)
obj.show()
obj2.show()
# parent.change_marks(40)
# print(parent.marks)
print(obj.__dict__)

