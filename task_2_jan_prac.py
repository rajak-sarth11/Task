# class User:
#     def login(self):
#         print("User logged in")

#     def save_to_db(self):
#         print("User saved in database")





# class save_to_db:
#     data = []
#     def __init__(self,name,id):
#         self.name = name
#         self.id   = id

#     def show(self):
#         print(self.id,self.name)    

# class User:
#     def __init__(self,name,id):
#         self.name = name
#         self.id = id
#         save_to_db.data.append(save_to_db(name,id))

#     @classmethod
#     def show(cls):
#         for i in save_to_db.data:
#             i.show()   

# U1  = User("Sarth", 101)
# U2  = User("Shivam",102)
# U3  = User("Ayush", 103)
# U4  = User("Abhay", 104)
# User.show()


#___________________________________Practie Quiestion_Make it Solid______________________________________
class Employee:
    def __init__(self, name, emp_type):
        self.name = name
        self.emp_type = emp_type # 'Permanent' ya 'Contract'

    # Problem 1: Ye SRP tod raha hai (Calculation + Printing)
    # Problem 2: Ye Open-Closed tod raha hai (Naya type aane par 'if' badhana padega)
    def calculate_and_print_salary(self):
        if self.emp_type == 'Permanent':
            salary = 50000
        elif self.emp_type == 'Contract':
            salary = 30000
        else:
            salary = 0
            
        print(f"Employee: {self.name} | Salary: {salary}")



# Use:
# e1 = Employee("Sarth", "Permanent")
# e1.calculate_and_print_salary()


#___________________________________________Solid Principle ________________________________
from abc import ABC, abstractmethod
class Employee(ABC):
    def __init__(self,name):
      self.name = name

    @abstractmethod
    def calulate_salary(self):
          pass 


class Permanent(Employee):
    def calulate_salary(self):
        return 20000
    
class Contract(Employee):
    def calulate_salary(self):
        return 12000   

class Intern(Employee):
    def calulate_salary(self):
        return 8000    
    

class Printer:
    def salary(self,employee):
        self.emp_salary = employee.calulate_salary()
        self.name = employee.name
        print("Employee Name   :: ",self.name)
        print("Employee Salary :: ",self.emp_salary)



E1 = Permanent("Sarth")
E2 = Intern("Bharat")


p = Printer()
p.salary(E1)
p.salary(E2)

