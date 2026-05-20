#@property → method ko variable bana deta hai
# 🔑 Getter–Setter kyun use karte hain? (points)

# 1️⃣ Data ko direct access se bachane ke liye
# 2️⃣ Validation lagane ke liye
# 3️⃣ Code ko clean aur readable banane ke liye
# 4️⃣ Future changes easy banane ke liye

# 🧠 Easy yaad rakhne ka formula

# Getter → value lene ke liye

# Setter → value set/change karne ke liye

# @property → dono ko variable jaisa bana deta hai

# 📌 One-line interview answer

# Getter is used to access data safely, and setter is used to modify data with validation.

class Electronic:
    def __init__(self, a, b):
        self.a = a 
        self.b = b


    #Getter method 
    @property
    def a_value(self):
        return self.a
    
    

    @a_value.setter
    def a_value(self,new):
        self.a = new
        print("New value is added ", self.a)

    



obj = Electronic(12,45)
obj.a_value = 90
print(obj.a_value)        