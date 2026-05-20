class Vechical:
    def color(self):
        print('red')

class Car():
    def model(self):
        print("audi")

class Mileage(Car,Vechical):
    def ml(self):
        print(3000)

class Price(Car):
    def rate(self):
        print(120000)
ob = Mileage()
ob.model()
ob.ml()
ob.color()
