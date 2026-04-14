#built in functions
'''print(dir("__builtins__"))'''

#fromkeys()

'''a="codegnan"
print(a)

print(list(a))
print(tuple(a))
print(set(a))

#print(dict(a))

b=dict.fromkeys(a)
print(b)

b=dict.fromkeys(a,"somu")
print(b)'''

#eval() evaluate

#it will acept any data type

'''while True:
    a=eval(input("a value"))
    b=eval(input("b value"))
    print(a+b)
    print(type(a))'''


#zip()-> we can combine multiple collections into one collection
'''a=[10,56,98,80,90]
names=['somu','lahari','harshi','bhanu']
print(a+names)

b=zip(a,names)
print(b)

c=list(zip(a,names))
print(c)

d=tuple(zip(a,names))
print(d)

z=dict(zip(a,names))
print(z)

f=set(zip(a,names))
print(f)'''

#enumearte()

'''names=("somu","lakshmi","siri")

b=dict(enumerate(names,100))
print(b)

b=list(enumerate(names,100))
print(b)'''

#ascii()
#chr()
'''print(chr(88))
print(chr(876543))
print(chr(9))
print(chr(8))'''

#order() ord
'''print(ord("5"))'''


'''for i in range(65,91):
    print(chr(i),end=" ")'''

'''for o in range(97,123):
    print(chr(o),end="")'''

'''name=input("enter the name;")
for i in name:
    print(i,'-',ord(i))'''



#anonymus functions:- anonymus functions are nameless functions
#we use lamda keyword to create anonymus function

#write a function to caluclate 2*x+5 where x=5

'''def f(x):
    print(2*x+5)
f(5)'''
'''while True:
    def value(x):
        x=int(input("value"))
        print(2*x+5)
    value(5)'''    
        
#syntax
#a=lambda arg:expr
'''a=lambda x:2*x+5
print(a(5))
a=int(input("a value"))
b=lambda x:2*x+5
print(b(a))'''

'''a=lambda b,c:b*c
print(a(22,23))'''

'''a=int(input("a value"))
b=int(input("b value"))
c=lambda a,b:b*a
print(c(a,b))'''

'''a=input("data")
b=lambda b:b.upper()
print(b(a))'''

'''a=input("a value")
b=input("b,value")
c=lambda a,b: a+b
print(c(a,b))'''

'''a,b=[(x) for x in input("enter the values").split(",")]
c=lambda a,b:(a+" "+b)
print(c(a,b))'''

#filter()
'''a=[2,3,4,5,6,7,8,9,55]
for i in a:
    if i%2==0:
        print(i,end=" ")


b=list(filter(lambda x:x%2==0,a))
print(b)'''

'''a=[[],(),set(),{},'',None,3,4.5,"python",6+9j,True]
b=list(filter(None,a))
print(b)'''

#map() ->each object from a collection and forms a new collection
'''a=[10,22,33,12,]
b=[122,222,123,33]
c=list(map(max,a,b))
print(c)
d=list(map(min,a,b))
print(d)'''


#runtime with map
'''a,b=map(int,input('enter value').split(','))
print(a+b)'''

'''a=list(map(int,input('enter val').split(',')))
print(a)

a=set(map(int,input('enter val').split(',')))
print(a)

a=tuple(map(int,input('enter val').split(',')))
print(a)'''

#task
#in dict
a=input('enter val')
b=dict(i.split(':')for i in a.split(','))
print(b)



 




