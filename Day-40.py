#Class Superclass constructor with arguments.
'''
class father:
    """Father class will have some property value"""
    def __init__(self,fproperty):
        self.property1 =fproperty
    def father_property(self):
        print(f'father property is {self.property1}')
        #print(f'father property is {father.property}')
class kid(father):
    def __init__(self,kporperty,fproperty):
        super().__init__(fproperty) #calling superclass constructor
        self.property =kporperty
    def kid_property(self):
        print(f'kid own property is {self.kproperty}')
        print(f'kid final property is \{self.kproperty + self.fproperty1}')
        #print(f'kid final property is {self.property + father.property}')
#val=kid(500000)
#val.kid_property()
#g=father(600000)
#g.father_property()
data=kid(500000,100000)
data.kid_property()
data.father_property()
        
'''
#Now let us understand--> Method Overriding-->what if parent class and
#child has same instance method name, now it overrides so it avoid
#we can either change the method name  or use super().method()

#Area Calculation scenarios
'''
class Square:
    """Square Area calculation with constructor and method overriding"""
    def __init__(self,x):
        self.x=x #instance attributes
    #Instamce method
    def sarea(self):
        print(f'Area of Square is{self.x*self.x}')

class Rectangle(Square):
    """Rectangel"""
    def __init__(self,x,y):
        super().__init__(x) #calling super class constructor
        self.y=y
    def rarea(self):
        print(f'Area of rectangle is {self.x*self.y}')

cal=Rectangle(7,5)
#print(dir(cal))
cal.rarea()
cal.sarea()


#Now in above class method names as same....
class Square:
    """Square Area calculation with constructor and method overriding"""
    def __init__(self,x):
        self.x=x #instance attributes
    #Instamce method
    def area(self):
        print(f'Area of Square is{self.x*self.x}')

class Rectangle(Square):
    """Rectangel"""
    def __init__(self,x,y):
        super().__init__(x) #calling super class constructor
        self.y=y
    def area(self):
        super().area() #calling superclass method
        print(f'Area of rectangle is {self.x*self.y}')

cal=Rectangle(7,5)
#print(dir(cal))
cal.area()
cal.area()

x,y=map(float,input("Enetr the valuer : ").split(','))
result=Rectangle(x,y)
result.area()
'''

#Multiple Inheritance-->One child class accuring propertied from multiple parent class...
#child(Genes)-->Mother,father

'''
class Baseclass1:
    pass
class Baseclass2:
    pass
class Baseclass3(Baseclass1,Baseclass2):
    pass
'''

#whatapp Scenarion:-
'''
class User:
    """User with simple feature"""
    def send_message(self):
        print("Send Message")

class Notifications:
    """User sending Notification"""
    def notification(self):
        print("Notification sent")
class PremiumUser(User,Notifications):
    """PremiumUser"""
    def premium(self):
        print("Accicing Premium features")

u1=PremiumUser()
u1.send_message()
u1.notification()
u1.premium()

'''

#Multilevel --> One class acquires properties from another class is level by level
'''
class GrandParent:
        pass
class Parent(GrandParent):
        pass
class child(Parent)
        pass
'''

class Users:
    def make_calls(self):
        print("Making video call")
class BusiessUsers(Users):
    def create_catlog(self):
        print("Display Catlog")
class VerifiedBussinessUsers(BusiessUsers):
    def verfication_badge(self):
        print("blue Tick Verified")
u1=VerifiedBussinessUsers()
u1.make_calls()
u1.create_catlog()
u1.verfication_badge()
u2=BusiessUsers()
u2.create_catlog()
u2.make_calls()
#u2.verfication_badge()  #it will an attribute error















    


















    




















































