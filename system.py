# ================================================
# 1. Base Class → Employee
# ================================================

class Employee:
    def __init__(self, name, base_salary):
        self.name = name
        self.base_salary = base_salary

    def calculate_salary(self):
        # Normal employee → only base salary
        return self.base_salary

    def get_info(self):
        return f"Name: {self.name}, Salary: {self.calculate_salary()}"

    @staticmethod
    def is_valid_salary(amount):
        return amount >= 0

    @classmethod
    def from_string(cls, employee_string):
        # Example: "Amit,50000"
        name, salary = employee_string.split(",")
        return cls(name, int(salary))


# ================================================
# 2. Subclass → SalesEmployee
# ================================================

class SalesEmployee(Employee):
    def __init__(self, name, base_salary, sales):
        super().__init__(name, base_salary)
        self.sales = sales

    def calculate_salary(self):
        return self.base_salary + (self.sales * 10)


# ================================================
# 3. Subclass -> Manager
# ================================================

class Manager(Employee):
    def __init__(self, name, base_salary, bonus):
        super().__init__(name, base_salary)
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.bonus


# ================================================
#  Bonus: Company Class
# ================================================

class Company:
    def __init__(self):
        self.employees = []

    def add_employee(self, emp):
        self.employees.append(emp)

    def total_salary(self):
        return sum(emp.calculate_salary() for emp in self.employees)


# ================================================
#  FINAL OUTPUT / DEMO
# ================================================

# Normal Employee
emp1 = Employee("Rahul", 30000)

# Sales Employee
emp2 = SalesEmployee("Sita", 25000, sales=100)

# Manager
emp3 = Manager("Vikram", 60000, bonus=15000)

# Employee created from classmethod
emp4 = Employee.from_string("Amit,50000")

# Check static method
print("Static Method Test:")
print(Employee.is_valid_salary(50000))   # True
print(Employee.is_valid_salary(-10))     # False

print("\nEmployee Info:")
print(emp1.get_info())
print(emp2.get_info())
print(emp3.get_info())
print(emp4.get_info())

# Company usage
print("\nCompany Salary Calculation:")
my_company = Company()
my_company.add_employee(emp1)
my_company.add_employee(emp2)
my_company.add_employee(emp3)
my_company.add_employee(emp4)

print("Total Salary Payout =", my_company.total_salary())