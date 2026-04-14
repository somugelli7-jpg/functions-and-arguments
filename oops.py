#oops:-objected oriented programming structure
#a class contains attributes or variables and methods or
#functions that can manipulate the data
#a class is the blueprint of an object
#an object is an initiation of a class
#methods or functions define inside the body of the class

#oops syntax
'''class classname():
    name="codegnan"
    age=2018
    place="vja"
    def fname(method):
        print(statements.....)
a=classname()
print(dir(a))
a.fname()'''

#class declaration
'''class details():
    name="somu"
    age=21
    place="vja"
    def display(self):
        print(self.name,self.age,self.place)
object instantiation
a=details()
print(dir(a))
a.display()'''

#object instantiation
'''class details():
    def data(self,name,age,place):
        self.name=name
        self.age=age
        self.place=place
    def display(self):
        print(self.name,self.age,self.place)
a=details()
print(dir(a))
a.data("somu",21,"vja")
a.display()
b=details()
b.data("cutie",21,"vja")#
b.display()'''


#object initialization
'''class details():
    #creating  a constructor
    def __init__(self,name,age,place):
        self.name=name
        self.age=age
        self.place=place
    def display(self):
        print(self.name,self.age,self.place)
a=details("somu",21,"vja")
a.display()
b=details("lahari",21,"vja")
b.display()'''

'''class details():
    def __init__(self):
        self.name=input('name')
        self.age=input('age')
        self.place=input('place')
    def display(self):
        print(self.name,self.age,self.place)
a=details()
a.display()'''

'''class somu():
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def display(self):
        print(self.name,self.age)
a=somu("ramu",21)
a.display()'''

'''class details():
    def __init__(self):
        self.name=input('name')
        self.age=int(input('age'))
    def display(self):
        print(input(self.name),int(input(self.age)))
a=details()
a.display()'''

#difference b/w_and__
#we generally use it for private variables,that means whenever we use double
#leading underscore for a variable our python interpreter treats it as a special
#variable in order to avoid name conflicts with methods in inner classes                                      
'''class Employee():
    def __init__(self):
        self.name="somu"
        self.mailid="somugelli7@gmail.com"
        self.__salary=100000
a=Employee()
print(dir(a))
print(a.name)
print(a.mailid)
print(a._Employee__salary)'''

'''class Employee1():
    def __init__(self):
        self.name="somu"
        self.mailid="somugelli7@gmail.com"
        self.__salary=100000                
class Employee2():
    def __init__(self):
        self.name="lahari"
        self.mailid="lahari@gmail.com"
        self.__salary=80000
class Employee3():
    def __init__(self):
        self.name="sweety"
        self.mailid="beluah@gmail.com"
        self.__salary=85000        
a=Employee3()
print(dir(a))
print(a.name)
print(a.mailid)
print(a._Employee3__salary)'''







