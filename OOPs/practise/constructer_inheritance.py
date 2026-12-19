class A:
    def __init__(self,x):
        self.x = x
        print("A: ", x)

class B(A):
    def __init__(self, x,y):
        super().__init__(x)
        self.y = y
        print("B: ",y)

class C(B):
    def __init__(self, x, y, z):
        super().__init__(x,y)
        self.z = z
        print("C: ",z)

c = C(10,20,30)