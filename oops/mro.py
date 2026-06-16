class A:
    label = "A: Base class"

class B(A):
    label = "B: Inherits from A"

class C(A):
    label = "C: Inherits from A"

#. which ever comes first in the inheritance list is chosen
class D(B, C):
    pass


cup = D()

print(cup.label)
