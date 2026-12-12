'''
Encapsulation--> It is one of the key fatries of OOP --> It actually bundles the attribute (data)
and methods into a single unit (class). It helps to maintain data integrity, privacy , maintaibility,
security....
It rstricts the direct external acces to prevent modifications

Typs of Attributes:
Public--> can be accessible anywhere inside and outside the class
Protedted-->we wanted to make it for internal use. can be accessible outside the class
Private-->hidden cannot be accessed directly

For usage of abive attributes we use underscore notation...
'''

#Usage of Public attributes
'''
class Users:
    """Public attribut usage"""
    def __init__(self,name):
        self.name=name  #public attribute
    def display(self):
        return f'{self.name} is a student of PFS-007 batch'
User1=Users('Deepak')
print(User1.display())

User=Users(['Deepka','Balakrishan','Nikhil'])
print(User.display())

User.name=['Deepka','Balakrishan','Nikhil','sakith']
print(User.__dict__)



class Users:
    """Public attribut usage"""
    def __init__(self,name):
        self.name='Deepka'  #public attribute
    def display(self):
        return f'{self.name} is a student of PFS-007 batch'

s1=Users('Ratnala Deepak')
print(s1.display())

#if u wanted to modify it compalsary..
s1.name="Ratnala Deepak"
print(s1.display())


#Usage of protected attributes--> we use single leading underscores
#It is just singled or intened only for internal use within class and its subclass....

class User:
    """User class with protected attributed"""
    def __init__(self,name,_otp):
        self.name=name  #Public attribute
        self.otp=_otp  #Protected attribute
    #Instance Method
    def display(self):
        print(f'{self.name} is in PFS-VSP-007 batch and is lazy sometimes')
        print(f'OTP to get access is {self.otp}')

u1 = User("Nikki",905925)
print(u1.name,u1.otp)
u1.display()
#we can also modify the protected attributes
u1._otp = 258369
u1.display()


#Private Attributes --->We use Special Notation as doubleLeading UnderScore
#Such as __Password  ---> Accessible Only inside the Class and Cannot Be
#Directly modified

class CodegnanPortal:
    """Codegnan Portal With Users data"""
    def __init__(self,username,_otp,__password):
        self.user =username #Public Attribute
        self.otp=_otp #Protected Attribute
        self.password = __password #Private Attributes
    #To access student Details
    def display(self):
        print(f"Student Username is {self.user}")
        print(f"Student has  Received OTP as {self.otp}")
u1 = CodegnanPortal("Kaushik",2415,"Kaushikvijay")
print(u1.__dict__)
u1.display()
'''

#In the above case we prefer NameMangling but the right way usage of
#Accessors and Modifiers in Python getter() and setter() methods
class codegnanportal:
    """Codegnan Portal with users data"""
    def __init__(self,username,_otp,__password):
        self.user = username #Public Attribute
        self._otp = _otp #Protected Attribute
        self.__password = __password  #Private Attribute
    #Usage of getter() method
    def get_password(self):
        return "**********"
    #To modify the private attribute we use setter() method\
    def set_password(self,new_password):
        if len(new_password) <= 6:
            print("Password criteria not matched , enter more that 6 characters")
        else:
            self.__password = new_password
            print(f'Now password is update to {self.__password}')
u1 = codegnanportal("bala",1546,"Jaiballaya")
print(u1.get_password())







































































