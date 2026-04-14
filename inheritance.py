#inheritance
#single heritance
'''class rbi():#rbi is parent class
    cash=100000
    def available_cash(cls):
        print("available cash is",cls.cash)
        print("available cash is", rbi.cash)
class sbi():#child class-1
    pass
class hdfc(rbi):#child-class-2
    cash=30000
    def new_cash(cls):
        print("new cash is",cls.cash+cls.cash)
        print("new cash is",cls.cash+rbi.cash)
a=hdfc()
a.available_cash()
a.new_cash()'''

#task multiple inheritance    
'''class father):
    weight=70
    def father_weight(wgt):
        print("father weight is",wgt.weight)
class mother():
    height=5.8
    def mother_height(hgt):
        print("mother height is",hgt.height)
class kid(father,mother):
    dob=2005
    def kid_dob(dbh):
        print("kid dob is",dbh.dob)
a=kid()
a.father_weight()
a.mother_height()
a.kid_dob()'''

'''class grandparent():
    acres=1000
    def grandparent_acres(aes):
        print("grandparent acres is",aes.acres)
class parent(grandparent):
    house='villa'
    def parent_villa(via):
        print("parent villa is",via.house)
class child(parent):
    carname='defender'
    def child_car(cer):
        print("child car is",cer.carname)
a=child()
a.child_car()
a.parent_villa()
a.grandparent_acres()'''
    
#super()
class parent():
    def __init__(self,name):
        self.name=name
        print("parent class constructor")
class child(parent):
    def __init__(self,name,age):
        super().__init__(name)
        self.age=age
        print("child class constructor")
c=child("somu",10)
print(c.name)
print(c.age)
















        












