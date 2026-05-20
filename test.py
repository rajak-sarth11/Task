# Create a class Student:
# Properties: name, age
# Method: details() (print name and age)
# Create two objects and call details().

# class Student:
#     def details(self, name, age):
#         print(name, age)
#
#
# ob = Student()
# ob.details('Sarth', 22)

#========================================================================================

# Create a class Book:
# Attributes: title, author, price
# Constructor me values set karein.
# A method info() bana kar output show karein.

# class Book:
#
#     def __init__(self, title, author, price):
#         self.title = title
#         self.author = author
#         self.price = price
#
#     def info(self):
#         print(self.title)
#         print(self.author)
#         print(self.price)
#
#
# ob = Book("Chemistry", "Rama", 1200)
# ob.info()

#=======================================================================

#Create:
#class Animal → parent
#class Dog → child
#Animal me method sound() = "Some sound"
#Dog me override karke "Woof!" print karein.
#Dog ka object bana kar dono check karein.
# class Animal:
#   def sound(self):
#       print("Animal Voice")
#
#
# class Dog(Animal):
#     def sound(self):
#         print("Dog Voice")
#
# ob = Dog()
# ob.sound()

#================================================================

#class A → parent
#class B → child of A
#class C → child of B
#Har class me ek method banaao.

#C ka object bana kar tino class ke methods call karo.

# class Car:
#     def model(self):
#         print("model")
#
# class bus(Car):
#     def price(self):
#         print("4000")
#
# class bike(bus):
#     def color(self):
#         print("Green")
#
# ob = bike()
# ob.model()
# ob.price()
# ob.color()

#==================================================

#Operator overloading
# class Calculation:
#     def __init__(self, x):
#         self.x = x
#     def __add__(self, other):
#         return self.x + other.x
#     def __sub__(self, other):
#         return self.x - other.x
#     def __mul__(self, other):
#         return(self.x * other.x)
#
# a = Calculation(10)
# b = Calculation(20)
# print(a+b)
# print(a-b)
# print(a*b)

#=================================================

# class Bike:
#     def __color(self):
#         print("Red")
#     _a = 10
#     def _data(self):
#         print("Pink")
#
#
# ob = Bike()
# # ob.__color()
# ob._data()
# print(ob._a)

#==================================================

class multiply:
    def __init__(self, x, y):
        self._x = x
        self._y = y
    def __str__(self):
        return f"value of x is {self._x} and y is {self._y}"
    def mul(self):
        print(self._x * self._y)
class addition(multiply):
    def addi(self):
        print(self._x+self._y)

class divide(addition):
    def divi(self):
        print(self._x/self._y)


obj = divide(2, 22)
obj.mul()
obj.addi()
obj.divi()
print(obj)

