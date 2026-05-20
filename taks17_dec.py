# class O: pass
#
# class A(O): pass
# class B(O): pass
# class C(O): pass
#
# class D(A, B): pass
# class E(B): pass
# class F(E, C): pass
#
# class G(D, F): pass
# class H(F): pass
#
# class X(G, H): pass
#
# obj = X()
# print(X.mro())
#
# [<class '__main__.X'>, <class '__main__.G'>, <class '__main__.D'>, <class '__main__.A'>, <class '__main__.H'>, <class '__main__.F'>, <class '__main__.E'>, <class '__main__.B'>, <class '__main__.C'>, <class '__main__.O'>, <class 'object'>]


#+++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++=

# class O:
#     def show(self):
#         print("O ")
#
# class A(O): pass
# class B(O):
#     def show(self):
#       print("B")
# class C(O): pass
#
# class D(A): pass
# class E(A, B): pass
# class F(B, C): pass
#
# class G(D, E): pass
# class H(E, F): pass
#
# class X(G, H): pass
#
# obj = H()
# print(H.mro())

# class O: pass
#
# class A(O): pass
# class B(O): pass
#
# class C(A): pass
# class D(A, B): pass
# class E(B): pass
#
# class F(C, D): pass
# class G(D, E): pass
#
# class H(F, G): pass
#
# obj = F()
# print(H.mro())

# #______________________________________________________________________
# class O: pass
#
# class A(O): pass
# class B(O): pass
# class C(O): pass
#
# class D(A, B): pass
# class E(B): pass
# class F(C): pass
#
# class G(D, E): pass
# class H(E, F): pass
#
# class I(G, H): pass
#
# print(I.mro())

#_____________________________________________________________________
# class O: pass
#
# class A(O): pass
# class B(O): pass
# class C(O): pass
#
# class D(A, B): pass
# class E(B): pass
# class F(C): pass
#
# class G(D, E): pass
# class H(E, F): pass
#
# class I(G): pass
# class J(H): pass
#
# class X(I, J): pass
#
# print(X.mro())

class O: pass

class A(O): pass
class B(O): pass
class C(O): pass
class D(O): pass

class E(A, B): pass
class F(B, C): pass
class G(C, D): pass

class H(E, F): pass
class I(F, G): pass

class J(H): pass
class K(I): pass

class L(J, K): pass

print(L.mro())