#polymorphism
#operator overloading
'''a=2;b=4
print(a+b)
print(a.__add__(b))
print(a.__add__(6))
print(a.__sub__(1))
print(a.__mul__(5))
print(a.__pow__(7))
print(a.__le__(8))
print(a.__ge__(5))
a=[1,2,3,4,5,6];b=[9,8,7,6,5,4]
print(a.__add__(b))
print(a.__getitem__(4))
print(b.__getitem__(3))
a="somu";b="lahari"
print(a.__add__(b))
a="somu";b="sweety"
print(a.__add__(","+b))
print("somu".__add__(" "+"sweety").title())'''

#overriding
'''class A():
    def __init__(self,a):
        self.a=a
    def __add__(self,value):
        return self.a*value.b
class B():
    def __init__(self,b):
        self.b=b
x=A(6)
y=B(4)
print(x+y)'''

#method overloading
'''class New():
    def sum(self,a=None,b=None,c=None):
        if a!=None and b!=None and c!=None:
            print("the sum is",a+b+c)
        elif a!=None and b!=None:
            print("the product is", a*b)
        else:
            print("program ends")
X=New()
X.sum()
X.sum(3,4,5)
X.sum(6,2)'''
    


'''class New():
    def sum(self,a=3,b=4,c=5):
        if a!=3 and b!=4 and c!=5:
            print("the sum is",a+b+c)
        elif a!=3 and b!=5:
            print("the product is", a*b)
        else:
            print("program ends")
X=New()
X.sum()
X.sum(6,2)'''

#method overriding
'''class PAWANKALYAN():
    def speak(self):
        print("PAWANKALYAN DO FLOP MOVIES")
class PRABHAS():
    def speak(self):
        print("just cutout chalu bomma blockbuster")
a=PAWANKALYAN()
b=PRABHAS()
a.speak()
b.speak()'''


'''class animal():
    def speak(self):
        print("animal make sound")
class dog():
    def speak(self):
        print("dog barks")
a=animal()
b=dog()
a.speak()
b.speak()'''












