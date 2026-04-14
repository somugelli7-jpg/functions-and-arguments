#variable length arguments
#variable length arguments are automatically stores in tuples
#and we use star arguments

'''def check(*a):
    print(a)
    print(type(a))
check()
check(2,3,4,5,6,7)
d=[5,6,7,8,9,10]
check(d)
e={3,4,5,6,7}
check(*e)
f={"name":"somu","city":"vja"}
check(f)'''

'''def check1(*a):
    d=2#creating a variable
    print(a)
    print(type(a))
    for i in a:
       
        if type(i) in (int,float):
            d=d+i
            print(d)
        
check1()
check1(2,3,4,5,6)
check1(2,3,4,5,6.2,8.9)
check1(2,3,44.4,4.78,"somu",4+9j,True,False)'''

#kwargs(**)
'''def details(**a):
    print(a)
    print(type(a))
details()
d={"idnos":[10,20,30],
  "names":["somanath","lahari","hasini"],
   "status":["p","a","p"]}
details(**d)'''   
    
'''def details(**a):
    print(a)
    print(type(a))
    for i in a:
        print(i)
    for i in a.keys():
        print(i)
    for i in a:
        print(a[i])
    for i in a.values():
        print(i)
    for i in a:
        print(i)
    for i in a:
        print(i,a[i])
    for i in a.items():
        print(i)
details()
d={"idnos":[10,20,30],
   "names":["somanath","lahari","hasini"],
   "status":["p","a","p"]}
details(**d)'''

#both * and ** usage
'''def final(*a,**b):
    print(a)
    print(b)
    print(type(a))
    print(type(b))
    d=0
    for i in a:
        d=d+i
        print(d)
    for i,j in b.items():
        print("key is",i)
        print("value is",j)
final()
data=(2,3,4,5,2,3.33,5)
final(*data)
details={"names":["somu","lahari","hansika"],
         "marks":[60,100,70]}
final(**details)
final(*data,**details)'''

#max,min,sum
'''print(max(10,20,30))
print(min(20,2,33))
a=(2345,345,2345)
print(sum(a))'''

























