class A:
    kl = 90
    @classmethod
    
    def k(cls,new):
       cls.kl = new  

class B(A):
    def f():
       print("F")

obj = B()     
# print(B.kl)
# B.k(89)
# print(A.kl)
# print(B.kl)
B.kl = 10
print(A.kl)
         