
# Global and local variables
# a variable inside and outside the function is called global and local variables
# a variable define above the function and accessible to the entire global space
# is called a global variable
# a variable inside the function is called local variable

 #first case of global variable
'''a=3
def check():
    print("inside value is",a)
check()
print("outside value is",a)'''

#second case of global variable
'''a=2
def check1():
    a=5
    a=a**2
    print("inside value is",a)
check1()
print("outside value is",a)'''

#third case of both global and local variables
'''a=4
b=3
def check2():
    a=7
    print("inside value is",a)
    a=10
    print("updated value is",a+5)
    b=12#local variable
    b=b+a
    print("value of b is",b)
check2()
print("a value is",a)
print("b value is",b)'''

# firth case usage of global keyword
#  when user wants to acess the global variable inside the function directly
#and carry forward the updated value even outside the function then we need to use
#global keyword
'''a=4
b=3
def check2():
    global a,b
    a=7
    print("inside value is",a)
    a=10
    print("updated value is",a+5)
    b=12#local variable
    b=b+a
    print("value of b is",b)
check2()
print("a value is",a)
print("b value is",b)'''

# Generators
# no tuple comprehension in above cases if we remove those braces and keep paranthesis
# then the outcome is generator

#a=[expr for var in collection/range] list comprehension syntax
'''a=[i for i in range(21)]
print(a)
print(type(a))'''

'''a=(i for i in range(16))
print(*a)
print(type(a))'''

'''a=(i for i in range(16))               
#print(list(a))
#print(tuple(a))
print(set(a))'''
                                 
# main definition for generator
# a generator is also a function which can be used as an iterator(loops)
# by producing group of values where we use yield keyword 
# YIELD VS RETURN
# return will terminate the function whereas yield can pass the function
# and go on with every sucessive iteration
'''a,b=[int(x) for x in input("enter the values").split(",")]
def check(a,b):
    while a<b:
        yield a
        a=a+1
        yield a
print(*check(a,b))'''        

'''a,b=[int(x)for x in input("enter the values").split(",")]
def check(a,b):
    while a<b:
        a=a+1
    return a
print(check(a,b))'''


#yield vs return
'''def mygen():
    #return "python"
    #return "java"
    #return "dsa"
    return "python","java","dsa"
print(*mygen())'''

#next()
'''d=mygen()
print(next(d))
print(next(d))
print(next(d))'''









