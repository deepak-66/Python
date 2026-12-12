'''
Regular Expression-->A Regular Expression (RegEx) is a sequence of characters that defines a search pattern.
It is used to search ,find ,match,extract,validate and replace text efficiently..

Python provide a build-in module  --> re --> Web Development, Data Validation,
Data Cleaning and text Processing...
'''

#\w--> Any word character (letter,underscore,digits) -->[a-zA-Z0-9]
#\d--> Any digit[0-9]
#\W--> Any non word characters(spaces,symbols)-->[^a-zA-Z0-9]
#\D--> Any non digits-->[^0-9]
#\s--> Any whitespace characters-->[\t\n\r]

import re
'''
text="Order Id: 4356"
result=re.search(r'\d+',text)
#result=re.search(r'\w+',text)
print(result)
print(result.start())#return the index of the start of the substring
print(result.group()#return the grouped object
print(result.end()#returns the index of end of the substring

a="\n"
print(a)
print(len(a))
b=r"\n"   #A raw string tells python to treat backslashes (\) also as a char
print(b)
print(len(b))  #Python treats \ and n as tow characters...
'''

#regular Expression Function --->re.match(),re.search(),re.findall(0,re.fullmatch()
#re.sub(),re.split()....


#re.match()--> Checks weather the pattern only at the beggining of the string...
#if the beginning matches --> it returns a match object
'''
result="Hello World"
#result="Hello Guys How was the day"
g=re.match(r"Hello",result)
#print(g)
if g:
    print("Match is found")
else:
    print("No Found")

#re.search()--> Search the entire string and return only thr first occurance of the patterns

text="Codegnan is of 9 years old and has 3 branches with 15 centers"
result=re.search(r"\d+",text)
print(result)
print(result.group())
#re.findall()-->returns all matches pattern as a list
h=re.findall(r'\d+',text)
print(h)
print(*h)


subjects="Python 3 Java 21 c++ HTML 5 CSS 3"
#from above case get all tech sTACK NAMES
#stack =re.findall(r'w+',subjects)
stack =re.findall(r'[A-Za-z]+',subjects)
print(stack)
versions=re.findall(r'[0-9]\d+',subjects)
print(versions)
'''
#re.finditer(),re.sub(),re.compile(),re.split()

#re.finditer()--> returns an iterator of match object.Ecah match object contains info
#such as --> Methods text ,starting index,ending

#we use it when we need both matched value and its position

import re
text="Python 45 Aptitude 60 FastApi 45"
result=re.finditer(r'[A-Za-z]+',text)
print(result)
#print(*result)
for i in result:
    print(i.group(),i.start(),i.end())


#you have text as below get only special characters form it
text="Python@123#"
h=re.findall(r"\w+",text)
print(h)
k=re.findall(r"^w+",text)
print(k)
l=re.findall(r"\W+",text)  #it returns symbol as \W-->matches it 
print(l)









































































