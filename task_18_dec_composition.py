class address:

    def __init__(self, city, state):
        self.city = city
        self.state = state

    def show(self):
        return f" {self.city} and state is {self.state}"


class Employee:

    def __init__(self, id, name, city, state):
        self.id = id
        self.name = name
        self.data = address(city,state) 

    def show(self):
        print(f"{self.name} id is {self.id} and city is {self.data.show()}")


#++++++++++++++++++++++++++++++++++++++++++++Company++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++

class Company:
    def __init__(self, company_name):
        self.company_name = company_name
        self.employees = []

    def add_employee(self, employee):
        self.employees.append(employee)

    def show_all_employees(self):
        print(f"Company: {self.company_name}")
        print("=" * 30)
        for emp in self.employees:
            emp.show()      

#++++++++++++++++++++++++++++++++++++++++++++Company++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++            



obj = Employee(101,'Sarth',"Sagar","Madhya Pradesh")
obj.show()

e1 = Employee(1, "Sarth", "Sagar", "Madhya Pradesh")
e2 = Employee(2, "Rahul", "Bhopal", "Madhya Pradesh")

company = Company("Infosys")
company.add_employee(e1)
company.add_employee(e2)

company.show_all_employees()