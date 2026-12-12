'''
Decorators are a gift wrappers for a function --> we use special symbol called as @

You have a gift (original function) and you want to add wrapping paper around it (extra code) without
changing the gift inside

#Normal function
def say_hello():
     print("Hello Guys hope you are doing well")

#now we create a wrapper funcation around it
#Instead of chaning it we want to use it and pass to another funcations

def shout(func):
    """Nested function"""
    def wrapper():
        print("Hey Boyss come fast...")
        func()
        print("ITS getting late come on")
        return wrapper

#in above case it rises NameError for shout as we have declared sout function below sqy_hello


#The right way is we should have it declared it and then use it
@shout
def say_hello():
    print("Hello Guys hope you r doing well")

say_hello()


1) shout takes say_hello as na input func()
2) wrapper adds extra print steps around func()
3) @shout swaps say_hello with wapper so calling say_hello() runs the extra steps automatically...


#let us ckeck above uscase with a login check decorator

current_user ={'name':'Vijay','is_logged_in':False}
def login_required(func):
    def wrapper():
        if not current_user['is_logged_in']:
            print("Access Denied... Please login first")
            return
        func()
    return wrapper
@login_required
def view_dashbord():
    print(f'Welcome to your Dasbord,{current_user["name"]}!')
#view_dashbord() #output:Access Denied
current_user["islogged_in"]=True
view_dashbord()
'''







