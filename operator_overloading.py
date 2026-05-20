class Sum():
    def sd(self,x):
        self.x = x

    def __add__(self, other):
        return self.x - other.x

d = Sum()
d.sd(10)

f = Sum()
f.sd(30)
print(f+d)

# class Animal:
#     def speak(self):
#         return "I am an animal."

# class Dog(Animal):
#     def speak(self):
#         return "Woof!"

# print(Dog().speak())

# class Dog:
#     def speak(self):
#         print("Bark")

# class Cat:
#     def speak(self):
#         print("Meow")

# def test(animal):
#     animal.speak()  # method hona chahiye, type koi bhi ho

# test(Dog())  # works
# test(Cat())  # works

# class Car():
#     def model(self):
#         print("Audi")

# class Bus():
#     def price(self,a):
#         a.model()
#         print('200')

# c = Car()
# b = Bus()
# b.price(c)
# class Number:
#     def __init__(self, x):
#         self.x = x

#     def __add__(self, other):
#         return self.x + other.x

# a = Number(10)
# b = Number(20)

# print(a + b)



