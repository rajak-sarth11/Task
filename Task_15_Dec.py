class Parent:
    school = "Delhgi"

    def __init__(self, name):
        print("Sarth")

    def Info(self, a, b):
        print("Addition", a+b)


class child(Parent):

    def __init__(self, a, b, c, name):
        self.a = a
        self.b = b
        self.c = c
        self.name = name
        super().__init__(name)


    def Data(self):
        print("HEllo")



ob = child(1, 2, 3, "Sarth")



#++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++


class Calculate:
    @classmethod
    def data(cls, a, b):
        print(a, b)

    def __init__(self, a, b):
        self.a = a
        self.b = b

    def show(self):
        print(self.a, self.b)

    @staticmethod
    def mul(a, b):
        return a*b

ob = Calculate(1, 2)
print(Calculate.mul(2, 3)) # class ke name is bhin call kr skate hai
print(ob.mul(2, 3)) # object se call ho jata hai but not recommanded
ob.show()
ob.data(2,3)
