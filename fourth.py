#fact
#n=int(input("enter your number:"))
'''def is_prime(n):
    print(n)
    count=0

if n>2
    for i in range(2,n+1):
        if n%i==0:
            count=count+1
    if count>2:
        orint("\n not prime")
    elif count==2:
        print("\n prime")
    else:
        print("\n not prime")
    return n
        '''''
#prime number
'''def is_prime(n):
    if n<2:
        return False
    for i in range(2,int(n**0.5)+1):
        if n%i==0:
            return False
    return True
print(f"result {is_prime(n)}")'''
'''count=0
    return n

print(f"result{is_prime(n)}")
'''
'''
n=int(input("enter your number:"))
def is_prime(n):
    if n<2:
        return "not prime"
    for i in range(2,int(n**0.5)+1):
        if n%i==0:
            return "not prime"
    return "prime"
print(f"result {is_prime(n)}")'
'''
#function in python'
'''function is a block of code which is used to implement some logic
key features of function:-
1)code reusability
2)organizing a program for an application as functional blocks
3)the function makes a program to be execute in a sequential or synchronize manner
4)a function can provide more accessibility as well as privacy'''
n=int(input("\n enter number:"))
#function creation
# defining function-->default parameter
def getnum():#calling a function
    #arguments:-the arguments are the part of calling a function where we can pass some data to a function to execute some operation 
    #parameters:parameters are which nothing but the data recieving in a function to perform some operations on it.
    #-->here the parameters are categorized on arguments recieving in a function.
    # -->based on this parameters they are classified or modified into
    # parameterized(which recieve parameters in fn) non parameterized(which does not recieve any parameters) and default parameterized 
    print(f"\n my num:{n}")
getnum()

def add(a,b):
    return a+b
#module in python:
#in python library we are having vast no of modules define in their library for different applications.
#ex:-1)FS Module
#2)REGx module
#3)NUM pile 
# pandas 
# cv(computer vision)
def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
def div(a,b):
    return a/b
def mod(a,b):
    return a%b