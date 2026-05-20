class Car():
    def model(self):
      print("Audi")

class Bus():
  def data(self,ans):
    ans.model()

a = Car()
b = Bus()
b.data(a)


