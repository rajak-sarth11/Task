class A: pass

class B(A): pass
class C(A): pass

class D(B): pass
class E(B): pass

class F(C): pass
class G(C): pass

class H(D, E): pass
class I(F, G): pass

class J(H): pass
class K(H): pass

class L(I): pass
class M(I): pass

class N(J, K, L, M): pass

print(N.mro())