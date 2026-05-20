class A:
    _s = 12

class B(A):
    @classmethod
    def ab(cls):
        print(cls._s)
a = A()
# print(a._s)
B.ab()

class C(B):
    @classmethod
    def cx(cls):
        print(cls._s)
C.cx()