#Class name car fist car

# class Car:
#     def Start(self):
#         print("Car started")



# class Vehcle:
#     def __init__(self):
#         self.begin = Car()
#         self.begin.Start()


# ob = Vehcle()

class Address:
    permanent_address = "Indore"
    def __init__(self, city, state):
        self.city = city
        self.state = state

    def method(self):
        return f"City is {self.city} and state is {self.state}"


class Student:
    def __init__(self, name ,roll,city,state):
        self.name = name 
        self.roll = roll
        self.city = Address(city,state)
    
    def show(self):
        print(f"{self.name} roll no is {self.roll} and address is", self.city.method())
        print(self.city.permanent_address)  
       
obj = Student("Sarth", 101 , "Sagar", "madhya pradesh" )        
obj.show()
