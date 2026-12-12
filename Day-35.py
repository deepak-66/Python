#Regular Expressions-->

import re
'''
#re.sub()-->it will substitute the guuven matched pattern
#replaces the matched text--> It replaces the all the occurances

text='I love driving the car ,i want to became a racer,i went to tirupati in my car'
result=re.sub(r"car","Train",text)
print(result)
r=re.sub(r" ","-",text) #or r=re.sub(r"\s","-",text)
print(r)

text='Python 45 days Codegnan 9 years'
j=re.sub(r"\d","*",text)
print(j)
j=re.sub(r"\D","*",text)
print(j)
j=re.sub(r"\W","*",text)
print(j)
j=re.sub(r"\w","*",text)
print(j)
'''
#re.fullmatch()--> check whether the entire string matches the given pattern
#--> mainly used in data validations such as email validation ,mobile number,PAN Validation, Aadhar Validation

'''
result=re.fullmatch(r'\d{10}','6281361727')
print(result)
print(result.group())
'''
#Mobile Number Validation --->must start with-> 6,7,8 and 9
#and also must number contain 10 digits only
'''
mobile=input("Enter Your Mobile Number: ")
if re.fullmatch(r"^[6-9]\d{9}",mobile):
    print("Valid Mobile Number")
    with open("data.txt","w")as f:
        f.write(mobile)
else:
    print("The Number is Invalid")

'''
#Email Validation-->
#starts with-> [A-Za-z0-9._%+-] -->Username
#@--> Mandatory symbol
#[A-Za-z0-9.-]+ Domine names
#\. -->Dot
#[A-Za-z]{2,}-->Domaine name extensions(.com,.in,.org etc.,)
#$-->end of the string
'''
mail= input("Enter the mail :")
if re.fullmatch(r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$',mail):
    print("valid mail")
else:
    print("Invalid")
'''

#re.split(),re.compile()
#re.split()--->split a string wherever the given pattern matches
'''
text="apple,banana:orange;grapes-kiwi-beetroot;coconut"
result=re.split(r'[,:;-]',text)
print(result)
'''
#re.compile()--->when the same pattern is used many times in a program
text='Python 30 Aptitude 20 SQL 20 Softskills 15 Problem Solving 15'
pattern=re.compile(r'[A-Za-z]+')
print(pattern)
for i in pattern.findall(text):
    print(i)
for i in pattern.finditer(text):
    print(i.group(),i.start(),i.end())


#task for today-->
#PAN Validation -->Validate the input as PAN Number
#Aadhar Validation -> must contain 12 digits
#Username validation --> only alphabets,digits,underscore,no spaces,no symbo

    
                   
























