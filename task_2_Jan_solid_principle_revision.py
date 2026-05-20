class School:
    data = []
    teacher = []
    def __init__(self, id, name):
        self.id = id 
        self.name = name
        School.data.append(self)
        print("School bala hia ye")

    # agr app ek class me do se jada init method banaoge to  apka last bala init hi chalega.
    # def __init__(self, id, name):       
    #     self.id = id                 
    #     self.name = name
    #     print("Teacher bala hain ye")
    #     # School.teacher.append(self)    

    def show(self):
        print( "----------------------- ")
        print(f"Id   :: {self.id}  ") 
        print(f"Name :: {self.name}") 
        print( "----------------------- ")
    
    @staticmethod
    def show_all():
        for i in School.data:
            i.show()


s1 = School(101, "Sarth Rajak")
s2 = School(102, "Subh Soni")
s3 = School(103, "Ajay Rajak")
s4 = School(104, "Rama jain")
T1 = School(101, "Karan Rajak")

School.show_all()