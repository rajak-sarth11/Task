class Car:
    color = "red"
    def __init__(self,model,mileage):
        self.model = model
        self.mileage = mileage
    def desc(self):
        print("The car ", self.model, " mileage have", self.mileage)



ob = Car("Nano",1000)
ob.desc()
# print(ob.model)
# ob.desc()