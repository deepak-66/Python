'''
Polymorphism--> Ply means many,morph-->forms

Method Overloading, Method Overrifing,Operator Overloading...

#HotStar--> FreeUser-->Premium User,Vip user

class Hotstar:
    """basic exaple to understand polymorphism"""
    def watch(self):
        print(f'Welcom to Hotster Home Page...content Loding')
    def watch(self,movie):
        self.movie=movie
        print(f'Loaded Hotster and wantching {self.movie}')
user=Hotstar()
user.watch('Deepak')

#now we extend above Method Overloading case with default arguments

class Hotstar:
    """MOL with default arguments"""
    def watch(self,movie=None):
        self.movie=movie
        if self.movie==None:
            print(f'Welcom to Hotster Home Page...content Loding')
        else:
            print(f'watching {self.movie}')
user1=Hotstar()
user1.watch()
user1.watch('Deepak')

#Method OverLoading with Varible lenght arguments usage

class Hotstar:
    """MOL with *args usage"""
    def add_to_watch_list(self,*movies):
        print(f'Movies added......')
        for movie in movies:
            print(f'User watching {movie}')
user=Hotstar()
user.add_to_watch_list("Leo","Vikram","Rajasaab","KA")

#Method OverLoding with type of arguments usage

class Hotstar:
    """checking the type of arguments"""
    def movies_list(self,content):
        if isinstance(content,str):
            print(f'Watching {content}')
        elif isinstance(content,list):
            print(f'Movies added')
            for movie in content:
                print(movie)
u1=Hotstar()
u1.movies_list("Vikram")
data=["Leo","Vikram","Rajasaab","KA"]
u1.movies_list(data)
'''

#Above class --> Method Overloading (comile time Polymorphism)

#Method Overriding-->Inheritance case (As when child class and parent class posses
#the same method name where we only want the behavior change for the both parent and child class).

#Different subcription Plans in Hotstar...
''''
class Free_User:
    """Method Overriding with Hotstar scenario of different subscription plan"""
    def watch(Free_User):
        print(f'Watching Free Content with Advertisements')
class VIP_User(Free_User):
    def watch(self):
        print(f'Watching Premium content without adverstistment')
class Primum_User(Free_User):
    def watch(sef):
        print(f'Watching live and premium Movies')

u1=Free_User()
u1.watch()
U2=VIP_User()
U2.watch()
U3=Primum_User()
U3.watch()


#Different Objects with same Method Exhibiting Differnt Behaviour
#If you want to access parent Class method also instead of overriding
#Super()

class Free_User:
    """Method Overriding with Hotstar scenario of different subscription plan"""
    def watch(Free_User):
        print(f'Watching Free Content with Advertisements')
class VIP_User(Free_User):
    def watch(self):
        super().watch()
        print(f'Watching Premium content without adverstistment')
class Primum_User(Free_User):
    def watch(sef):
        super().watch()
        print(f'Watching live and premium Movies')
u1=Primum_User()
u1.watch()
u2=VIP_User()
u2.watch()

#if You can transform the above Hierarchical to Multilevel
#premium User grt all access...

#Operator Overloding-->+,-,*,/
#Magic Method or Dunder Mthods

a=15;b=12
print(a+b)
print(a.__add__(38))
print("Codegnan"+"Python")
print("codegnan".__add__("Python"))


a="Codegnan is in Vizag"
print(a)
print(a.__str__())  #it return same as output

a=[1,2,3,4,5,5,5];b=[29,3,4,5,5,65,]
print(a+b) #merging
print(a.__add__(b))
'''

class watchHistory:
    """Watch History"""
    def __init__(self,hours):
        self.hours=hours
    def __add__(self,other):
        return self.hours+other.hours
    def new(self):
        return f'Watching content for {self.hours} hours'

#u1=watchHistory(100)
#u2=watchHistory(88)
#print(u1+u2) #TypeError
#print(u1.hours+u2.hours)
u1=watchHistory(100)
u2=watchHistory(88)
print(u1+u2)
print(u1.new(),u2.new())














































































