'''
Built-if modules-->Math,os,sys,platform,random,time,datetime...

import math #it has all math constants,triginmetric and basic math function

#print(help(math)) #we can use help(obj) to get complete reference
print(math.ceil(2.1)) #it return the next higher value
print(math.floor(3.9)) # it return thr lowest value of given value-->int
print(math.e) #it returns the exponential value
print(math.exp(2))
print(math.log(2))
print(math.log10(2))
print(math.pi)
print(math.factorial(5))#-->120
print(math.pow(3,2))    #
print(math.trunc(5.5))
print(math.modf(5.43))
'''
#OS Module--->os module provide functions to interact with the operating system

import os
#Current directory
'''
print(os.getcwd())
print(os.listdir())
for i in os.listdir():
    print(i)

#we can also create a folder and remove folder

#print(os.mkdir("Deepak"))  #-->it create the folder in this path
#print(os.removedirs("Deepak")) #-->it remove the folder in this path permanently
print(os.path.exists("Deepak"))

import sys
print(sys.version)
print(sys.path)

#platform-->system and platform Information
import platform
print(platform.system())  #-->returns the ur OS name
print(platform.release())  #-->returns the OS release version
print(platform.processor())
'''
#random-->generating random number and choice
import random,time
#print(random.random())  #it return a value in interval of [0,1]

#to generate random intergers
#print(random.randint(1,10))
for i in range(10):
    print(random.randint(1000,9999))
    time.sleep(5)  #we can keep number of second as input
#lets geta word
user=input("Enter any-->Rock,Paper,Scissor:").lower()
print(User)
system=random.choice["rock","paper",'scissor']
print(system)


























