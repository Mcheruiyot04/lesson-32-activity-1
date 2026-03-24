class A:
    def __init__(self,a):
        self.a=a
    def __lt__(self, other):
        if self.a<other.a:
            return("object 1 is less than object 2")
        else:
            return("object 2 is not less than object 1")
        
    def __eq__(self, other):
        if self.a == other.a:
            return("object 1 is equal to object 2")
        else:
            return("object 1 is not equal to object 2")
        
obj1=A(10)
obj2=A(20)
print(obj1<obj2)

obj3=A(15)
obj4=A(12)
print(obj3==obj4)