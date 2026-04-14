#function
#1)a function is a block of organized,reusable code and that is used to
#perform a single or multiple tasks

#2)python give inbuilt functions like print,you can make your own function also
#and this are called user define functions

#3)functions blocks begin  with the keyword def followed by the function name and
#paranthesis{},()

'''a=10
b=20
print("the sum is", a+b)
print("the diff is", a-b)
print("the product is",a*b)'''

'''a=10000
b=30000

print("the sum is", a+b)
print("the diff is", a-b)
print("the product is",a*b)'''

'''def caluclate(a,b):
    print("the sum is", a+b)
    print("the diff is", a-b)
    print("the product is",a*b)
caluclate(10,20)
caluclate(2000,3333)
caluclate(33333333333333,9987643211345678)'''

'''def caluclate(a,b):
    print("the division is", a/b)
    print("the power is", a**b)
    print("the mnodulus is",a%b)
caluclate(10,20)
caluclate(10000000002376543234567,23456789009876543212345678)'''

#...........Functions With Arguments.............
#keywords and positional arguments
'''def Details(id,name,mailid):
    id=10
    name="somu"
    mailid="somugelli7@gmail.com"
    print(id,name,mailid)
Details(id="id",name="name",mailid="mailid")'''    
    
'''def Details(id,name,mailid):
    print(id,name,mailid)
Details(id="id",name="name",mailid="mailid")
Details(id=20,name="somu",mailid="somug7@gmail.com")
Details(id=300,name="somanath",mailid="somanath@gmail.com")
Details(4000,"diviz","d@gmail.com")
Details(30,"gellivssd","gelli@gmail.com")'''

#default arguments

'''def Grocery(item,price):
    print("item is %s" %item)
    print("price is %.2f" %price)
Grocery("sugar",120)'''

'''def Grocery(item="rice",price=1500):
    print("item is %s" %item)
    print("price is %d" %price)
Grocery()'''

'''def Grocery(item,price=200):
    print("item is %s" %item)
    print("price is %d" %price)
Grocery('ghee')'''    
     

'''def Grocery(price,item="soap"):
    print("item is %s" %item)
    print("price is %d" %price)
Grocery(150)'''    
     
#cake price,quantity code
'''def cake(name="choclatecake",price=1000,quantity="kilo"):
    print('item is %s' %name)
    print('price is %d'%price)
    print('quantity is %s'%quantity)
cake()'''


#arguments-> * is used to unpack the elements
'''a=[2,3,4,5,6,7,8]
print(a)
print(*a)'''

'''b=(2,3,4,5,6,7,8)
print(b)
print(*b)
print(type(b))'''

'''c=[4,5,6,7]
print(c)
print(*c)
print(type(c))'''

'''print(d)
print(*d)
print(type(d))'''

'''a,*b,c=2,3,4,5,6,7,8
print(a)
print(*b)
print(c)'''














    
