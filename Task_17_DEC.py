class O:
    pass

class A(O):
    pass

class B(O):
    pass

class C(O):
    pass

class X(A,B,C):
    pass

class Y(B,C):
    pass

class P(X,Y):
    def show(self):
        print("Data P class")
    pass


obj = P()
obj.show()
print(P.mro())