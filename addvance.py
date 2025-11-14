# print(1234567890)
# class Wish:#Creating a class
#     def hello(self):#called as methods(THAT ARE DEFINED INSIDE THE CLASS)("SELF" is a keyword )
#         print("Good morning All")
# obj=Wish()#to call the class we need to create object (obj can be any name)
# obj.hello()#calling method to execute
# class Wish:
#     def mrg(self):
#         print("Good Morning All")
#     def evng(self):
#         print("good evening All")
# obj=Wish()
# # obj.mrgd()  it is interpreted so it wont go for next line
# obj.evng()

# class wish:
#     def mrg(self,Name):
#         print("good morning ",Name)
#     def evg(self,Name):
#         print("good Evening",Name)
# obj=wish()
# obj.mrg("Tharak")
# obj.mrg("venkateswar")
# obj.evg("puli")

#word Analyzer
# class Word_Analyzer:
#     def count_Elements(self,word):
#         return len(word)
# WA=Word_Analyzer()
# print(WA.count_Elements("TharakaVenkateswar"))

#str to lower case
# str="ThaRak"
# print(str.lower())
# class Word_Analyzer:
#     def to_Lower(self,word):
#         return word.lower()
# WA=Word_Analyzer()
# print(WA.to_Lower("THARAKaa"))

# class Upper:
#     def to_Upper(self,Word):
#         return Word.upper()
# Upp=Upper()
# print(Upp.to_Upper("VenkaTeswar"))


# sentence operations
# class Sen_opr:
#     def Len_Word(self,wordlen):
#         return len(wordlen.split())
# SenLen=Sen_opr()
# print(SenLen.Len_Word("My Name Is Tharak"))

# first last word
# class Sentence:
#     def first_last(self,word):
#         words=word.split()
#         #return words[0],words[-1] to print first and last words
#         return words[::-1]
# so=Sentence()
# print(so.first_last("tharak here talking about python"))

# class calculator:
#     def add(self,num1,num2):
#         return "Sum of",num1,"and",num2,"is",num1+num2
#     def sub(self,num1,num2):
#         return num1-num2
#     def mul(self,num1,num2):
#         return num1*num2
#     def div(self,num1,num2):
#         return num1/num2
#     def square(self,num):
#         return num**2
#     def cube(self,num):
#         return num**3
# Op=calculator()
# print(Op.add(10,12))
# print(Op.sub(20,14))
# print(Op.mul(20,15))
# print(Op.div(20,13))
# print(Op.square(3))
# print(Op.cube(3))#cant define variables here for declaring

#__init__() method
# class Hello:
#     def __init__(self,parameter):
#         self.parameter=Value
# class Student:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
# S=Student("Tharak",21)
# print(S.name)
# print(S.age)

# class Student:
#     def __init__(self,marks):
#         self.marks=marks
#     def Marks(self):
#         marks=75
#         print(marks+11)
#     def Marks1(self):
#         print(self.marks+10)
# S=Student(85)
# S.Marks()
# S.Marks1()
        

# class Car:
#     def __init__(self,Brand,Color):
#         self.Brand=Brand
#         self.Color=Color
# obj=Car("BMW","Black")
# print("Car Brand is ",obj.Brand,"color is ",obj.Color)

# class Python1:
#     def __init__(self):
#         print("This is python OOPs")
    
# S=Python1()
# S1=Python1()

# class Add:
#     def __init__(self,a,b):
#         print(a+b)
# S2=Add(10,20)

# class Employee:
#     def __init__(self,Name,Email,Salary):
#         self.Name=Name
#         self.Email=Email
#         self.Salary=Salary
# Obj=Employee("Tharak","tharak@gmail.com",100000)
# print("Employee name is",Obj.Name," email ID is ",Obj.Email,"salary is",Obj.Salary)

# class Wish:
#     Name="Tharak"
#     def Employ(self):
#         print("Employee name is ",self.Name)
# obj=Wish()
# obj.Employ()
# print(obj.Name)

# class CountV:
#     count=0
#     def __init__(self,Name):
#         self.Name=Name
#         CountV.count+=1
# obj1=CountV("Tharak")
# obj2=CountV("Venkateswar")
# obj3=CountV("Puli")
# print(CountV.count)

#Inheritance
#Single Inheritence
# class Single_In:#parent class
#     def Method1(self):
#         print("This is class 1")
# class Class(Single_In):#(single-in is inheriting the data from it to class )   "child class"
#     def Method2(self):
#         print("This is class 2")
# Obj=Single_In()
# obj2=Class()
# Obj.Method1()
# obj2.Method2()
# obj2.Method1()

# class Parent:
#     def Parent_Method(self):
#         print("This is parent 1 method")
#     def Parent_Method2(self):
#         print("This is parent 2 method")
# class Child(Parent):
#     def Child_Method1(self):
#         print("This is child 1 method")
# obj=Child()
# obj.Parent_Method()
# obj.Child_Method1()
    
#Advance Calculator
# class Adv_Cal:
#     def Add_val(self,a,b):
#         print(a,"+",b,"is ",a+b)
#     def Sub(self,a,b):
#         print(a,"-",b,"is",a-b)
#     def Mul(self,a,b):
#         print(a,"*",b,"is",a*b)
#     def div(self,a,b):
#         print(a,"/",b,"is",a/b)
#     def floor_Div(self,a,b):
#         print(a,"//",b,"is",a//b)
# class Squre(Adv_Cal):
#     def square(self,a):
#         print("Square is",a**2)
#     def Cube(self,a):
#         print("Cube is ",a**3)
# obj=Squre()
# obj.Add_val(2,4)
# obj.Mul(2,4)
# obj.square(3)
# obj.Cube(4)
# obj.div(4,3)
# obj.floor_Div(4,3)

# class Student:
#     def Info(self,Name,Marks):
#         self.Name=Name
#         self.Marks=Marks
# class MArks(Student):
#     def Marks1(self):
#         print("Name is",self.Name,"MArks is",self.Marks)
# obj=MArks()
# obj.Info("Tharak",25)
# obj.Marks1()

#Multilevel Inheritance
# class Grand_Parent:
#     def GP_Method(self):
#         print("This is GRand Parent Method")
# class Parent(Grand_Parent):
#     def P_Method(self):
#         print("This is Parent Method")
# class Child(Parent):
#     def C_Method(self):
#         print("This is child class method")
# obj=Child()
# obj.GP_Method()
# obj.C_Method()
# obj.P_Method()

#Multiple Inheritence
# class A:
#     def A_Met(self):
#         print("1ST Method!!!")
# class B:
#     def B_Met(self):
#         print("2ND Method!!!")
# class C(A,B):
#     def C_Met(self):
#         print("3RD Method!!!")
# obj=C()
# obj.A_Met()
# obj.B_Met()
# obj.C_Met()
# #obj1=A()
# # obj1.C_Met() Attribute Error

# class Cat:
#     def Land_Animal(self):
#         print("It Can Walk")
# class Fish:
#     def Aquatic_Animal(self):
#         print("It can swim")
# class Duck(Cat,Fish):
#     pass
# obj=Duck()
# obj.Land_Animal()
# obj.Aquatic_Animal()
# print(obj)

# class Credit_Card:
#     def Cre_Fe(self):
#         print("You Can Purchase Online")
# class Debit_Card:
#     def Deb_Fe(self):
#         print("You can withdraw Money")
    
# class Bank_Cus(Credit_Card,Debit_Card):
#     def bal(self,amount):
#         self.amount=amount
#         print("money bal is ",self.amount)       
# obj=Bank_Cus()
# obj.Cre_Fe()
# obj.Deb_Fe()
# obj.bal(10000)

#Hierachy
# class parent:
#     def p_method(self):
#         print("This is parent Method")
# class Child1(parent):
#     def C1_method(self):
#         print("This is Child 1")
# class Child2(parent):
#     def C2_method(self):
#         print("This is child 2")
# og=Child2()
# og.p_method()
# og.C2_method()
# og2=Child1()
# og2.p_method()
# og2.C1_method()


# class A:
#     def CA(self):
#         print("Class A ")
# class B(A):#Single level
#     def CB_A(self):
#         print("Class B")
# class C(B):
#     def CAB_C(self):
#         print("Class C")
# class D(B,C):#Multilevel Inherit
#     def CABC_D(self):
#         print("Class D")
# class E(A):
#     def C_A(self):
#         print("Class E")
# obj=C()
# obj2=D()
# obj3=E()
# obj.CA()
# obj2.CABC_D()
# obj3.CA()

# class Animal:
#     def Sound(self):
#         print("Bow Bow !!!")


#Polymorphism
#Method OverRiding
# class Parent:
#     def method1(self):
#         print("This is Parent class")
# class Child:
#     def method1(self):
#         print("This is Child Class")
# obj1=Child()
# obj1.method1()
# obj2=Parent()
# obj2.method1()

# class Parent:
#     def method1(self,a,b):
#         print(a+b)
# class Child:
#     def method1(self,a,b):
#         print(a*b)
# obj1=Child()
# obj2=Parent()
# obj2.method1(10,5)
# obj1.method1(10,5)

# class Vehicle:
#     def Start(self):
#         print("Engine starting")
# class Car(Vehicle):
#     def Start(self):
#         super().Start()
#         print("engine Started ready to go!!!!🚗")

# V=Vehicle()

# V.Start()
# S=Car()
# S.Start()


# class Parent:
#     def method1(self):
#         print("This is Parent class Method")
# class Child(parent):
#     def method1(self):
#         super().method1()
#         print("This is Child Class Method")
# obj1=Child()
# obj1.method1()

# class Add:
#     def addition(self,a=10,b=5):
#         print(a+b)
# class Multiplication(Add):
#     def Multi(self,a=10,b=5):
#         super().addition()
#         print(a*b)
# class Add_Multi(Add):
#     def add1(self):
#         super().addition(10,10)#to pass values here can also executed
# obj=Add_Multi()
# obj.add1()
# obj2=Multiplication()
# obj2.Multi()
# obj2.addition()

#positional Arguments
# def adding(a,b):
#     print(a+b)
# adding(10,30)
# def wish(Name,Age):
#     print("Name is",Name,"Age is ",Age)
# wish(21,"Tharak")# where the assigning happens with same position of giving
# #wish(21,24,24) here it comes type error

#keyword arguments
# def Wish(Name,Age):
#     print("Name is",Name,"Age is ",Age)
# Wish(Age=21,Name="Tharak")


#default 
# def Wish(Age=21,Name="Tharak"):
#     print("Name is",Name,"Age is ",Age)
# Wish()

#Method Overloading
# class Addition:
#     def add(self,a=0,b=0,c=0,d=0):
#         print(a+b+c+d)
# obj=Addition()
# obj.add(10,11,2,3)
# obj.add(2)
# obj.add(1,2)


# class Student1:
#     def __init__(self,a):
#         self.a=a
#     def __add__(self,other):
#         return self.a+other.a#using this method we can add 2 classes values!!
#     def __sub__(self,other):
#         return self.a-other.a
#     def __mul__(self,other):
#         return self.a*other.a
#     def __truediv__(self,other):
#         return self.a/other.a
#     def __mod__(self,other):
#         return self.a%other.a
#     def __gt__(self,other):
#         return self.a >other.a
#     def __lt__(self,other):
#         return self.a<other.a
#     def __eq__(self, value):
#         return self.a==value.a
    

# S1=Student1(50)
# #print(S1+S1) type error can't use two classes addition we need to use Magic Method
# print(S1+S1)
# S2=Student1(20)
# print(S1+S2)
# S3=Student1(10)
# print(S2-S3)
# print(S2*S3)
# print(S2/S3)
# print(S1%S2)
# print(S1<S3)
# print(S1>S3)
# print(S1==S2)

# class Bank:
#     def __init__(self,Name,Bal):
#         self.Name=Name
#         self.__Bal=Bal
        
#     def deposit(self,amount):
#         if 0<amount:
#             self.__Bal+=amount
#             print("Deposited amount is",amount,"Available Balance is ",self.__Bal)
#         else:
#             print("Deposit amount should be Positive")
#     def withdraw(self,amount):
#         if 0<amount<=self.__Bal:
#             self.__Bal-=amount
#             print("withdrawn Amount is ",amount,"Balance is ",self.__Bal)
#         else:
#             print("invalid or insufficient Balance")
#     def getbalance(self):
#         return "Name :",self.Name,"Balance :",self.__Bal
# BD=Bank("Tharak",100000)
# BD.deposit(1000)
# BD.withdraw(100)
# print(BD.getbalance())
# print(BD.Name)
#print(BD.__Bal)  private variable cannot be accessed it shows attribute error

#patient health record
# class Patient:
#     def __init__(self,Name,Des,Age):
#         self.Name=Name
#         self.__Des=Des
#         self.Age=Age
#     def details(self):
#         print("Patient Name is",self.Name,"Age is ",self.Age)
#     def Pat_desease(self,password):
#         if password=="Tharak@123":
#             print("Patient desease is ",self.__Des)
#         else:
#             print("Invalid credentials")
        
# Det=Patient("Tharak","Canceer",21)
# Det.details()
# Det.Pat_desease("Tharak@12")
        
# class Employee:
#     def __init__(self,Name,Salary):
#         self.Name=Name
#         self.__Salary=Salary
#     def set_Sal(self,new_Salary):
#         if 0<new_Salary:
#             self.__Salary+=new_Salary
#             print("The salary credicted is ",new_Salary)
#         else:
#             print("No salary credicted  ")
#     def get_Sal(self,password):
#         if password=="Salary@123":
#             print("Salary is ",self.__Salary)
# De=Employee("Tharak",20000)
# # De.set_Sal(30000)
# De.get_Sal("Salary@123")

# class Car:
#     def __init__(self,model):
#         self.model=model
#         self.__speed=0#private given in the same parameter need not to declare again
# class Gear(Car):

#         def G1(self,Value):
#             if 0>=Value<=100:
#                 self.__speed+=Value
#                 print("1st gear speed limit is 100")
#             else:
#                 print("switch to second gear")
#         def G2(self,Value):
#             if 100>Value<=150:
#                 self.__speed+=Value
#                 print("2nd gear speed limit is 200")
#             else:
#                 print("switch to third")
#         def G1(self,Value):
#             if 150>Value<200:
#                 self.__speed+=Value
#                 print("3rd gear speed limit is 200")
#             else:
#                 print("out of Speed limit")
#         def getSpeed(self):
#             print("Speed is",self.__speed)
# Sp=Gear()
# Sp.accelerate(int(input("enter Speed:")))

# Sp.getSpeed()

#calculator with hidden logic
# class Calculator:
#     def __init__(self):
#         self.__secret_code="Password"
#     def add(self,a,b):
#         return a+b
#     def calculate(self,a,b,password):
#         if password==self.__secret_code:
#             return self.add(a,b)
#         else:
#             return "Incorrect password"
# c=Calculator()
# print(c.calculate(12,13,"Password"))
# print(c.calculate(12,13,"pasord"))

#Abstract Method
# from abc import ABC, abstractmethod


# class Shape(ABC):#abstraction method
#     @abstractmethod
#     def area(self):#abstractmethod
#         pass
#     def show(self):#normal (concrete) method
#         print("this is shape")
# class Circle(Shape):# derived class
#         def __init__(self,radius):
#             self.radius=radius
#         def area(self):
#             return 3.14*((self.radius)**2)
# #Cir=Shape() error cannot instantiate abstract error
# Cir=Circle(10)
# Cir.show()
# print("Area of circle:",Cir.area())
        
# class Calculator(ABC):
#     @abstractmethod
#     def add(self,a,b):
#         pass
#     @abstractmethod
#     def substract(self,a,b):
#         pass
#     @abstractmethod
#     def multiplication(self,a,b):
#         pass
# class Calculation(Calculator):
#     def add(self,a,b):
#         # self.a=a
#         # self.b=b
#         print(a+b)
#     def substract(self,a,b):
#         # self.a=a
#         # self.b=b
#         print(a-b)
#     def multiplication(self,a,b):
#         # self.a=a
#         # self.b=b
#         print(a*b)
# cal=Calculation()
# cal.substract(3,4)
# cal.multiplication(4,5)
# cal.add(3,4)

# class Vehicle(ABC):
#     @abstractmethod
#     def Start_Eng(self):
#         pass
#     @abstractmethod
#     def Stop_Eng(self):
#         pass
# class Car(Vehicle):
#     def Start_Eng(self):
#         print("Engine starting....🚗")
#     def Stop_Eng(self):
#         print("Engine started ready to go...🚗💨💨💨")
# C=Car()
# C.Start_Eng()
# C.Stop_Eng()

# class Home(ABC):
#     @abstractmethod
#     def Turn_on(self):
#         pass
#     def Turn_Off(self):
#         pass
# class Light(Home):
#     def Turn_on(self):
#         print("light turning on🚨")
#     def Turn_Off(self):
#         print("Turning off 💡")
# class Fan(Home):
#     def Turn_Off(self):
#         print("🪭 turning on")
#     def Turn_on(self):
#         print("🪭 turning off")
# L=Light()
# F=Fan() 
# L.Turn_Off()
# L.Turn_on()
# F.Turn_on()
# F.Turn_Off()


# Advance DS
# l=[1,2,3,4,5,6,7,8,9,10]
# Even=[]
# odd=[]
# for i in l:
#     if i%2==0:
#         Even.append(i)  #even
#     else:
#         odd.append(i)
# print(Even)

# for i in l:
#     if i%2!=0:
#         odd.append(i)
# print(odd)
#l[start:End-1:stepsize]
#slicing
# print(l[2])
# print(l[:5:2])
# print(l[5:])
# print(l[:4])
# print(l[:])
# print(l[::-1])
# print(l[1::2])
# L1=[]
# EvenSqr=[]
# Odd_Sqr=[]
# EvSqr=[]
# OddSqr=[]
# for i in L1:
#     if i%2==0:
#         EvenSqr.append(i**2)
#     else:
#         Odd_Sqr.append(i**2)
# print(EvenSqr)
# print(Odd_Sqr)

# for i in range(1,11):
#     if i%2==0 and i!=0:
#         EvSqr.append(i**2)
# print(EvSqr)
# for i in range(1,11):
#     l.append(i)
# sqr=[i**2 for i in range(1,11) if i%2==0]
# print(sqr)
# Odd=[i**2 for i in range(1,11) if i%2!=0]
# print(Odd)

# l1=[[1,2],[3,4],[5,6],[7,8]]
# l2=[]
# for i in l1:
#     for j in i:
#         l2.append(j)
# print(l2)
# print(l1[0][1])
# flat=[j for i in l1 for j in i]
# print(flat)
#Lamba
# def add(a,b):
#     print(a+b)
# add(3,4)
# add=lambda x,y:x+y
# print(add(5,4))
# sqr=lambda x:x**2
# print(sqr(3))

#map function in lambda
# num=[1,2,3,4,5]
# #map-->apply function
# sqred=list(map(lambda x:x**2,num))
# print(sqred)
# # filter elements  based oon a condition(True /False)
# num2=[1,2,3,4,5]
# Even=list(filter(lambda x:x%2==0,num2))
# print(Even)

#Zip
#combines two or more iterable index by index
# names=["A","B","C"]
# Marks=[87,75,98]
# result=list(zip(names,Marks))
# print(result)

#set   
# L=[1,2,3,1,2,4,3]
# uniaue=list(set(L))
# print(uniaue)

#set methods there is no index value
#1.add () --> single element
# s={1,2,3}
# s.add(4)
# print(s)

#Multiple elements
#2.update()--> Add Multiple elements
# S={1,2,3,4,4,4,4,5}
# S.update([5,4,3])
# print(S)
# to remove an element we use remove() but if element not found it gives error
# S.remove(1)# If element is not there it shows error
# S.discard(10)
# print(S)
# s={1,2,3,4,5,6}
# print(s)
# val=s.pop()
# print(s,val)
# s.clear()
# print(s)
# Mathematical set operations
# A={1,2,3,4,5,6}
# B={4,5,6,7,8}
# print(A.union(B)) # for union and giving single value element
# print(A|B)  # symbol for Union

# intersection & is the symbol
# print(A.intersection(B))
# print(A&B)

# difference() elements in one not in other
# print(A.difference(B))
# print(A - B)

##Symmetric difference ()Elements not common on boath
# print(A.symmetric_difference(B))
# print(A^B)

#Dictionary
from posixpath import split


D1={
    "Name":"Nani",
    "Marks":47
}
# print(ex)
# print(type(ex))
# print(ex.keys()) #key only
# print(ex.values())#values only
# print(ex.items())#key aswell as Value

#Types

# l1=[]
# print(type(l1))
# l2=()
# print(type(l2))
# a={}
# print(type(a))
# a=set()
# print(type(a))
#update() Updates new value to the dictionary
# D1.update({"location":"hyd"})
# print(D1)
# #pop ()   removes the key value pair or value through key
# removed=D1.pop("location")
# print(removed)
# print(D1)

#Count Duplicate Chars in a string
# from collections import Counter
# nums=[1,2,2,3,3,3,4]
# count=Counter(nums)
# print(count)

# fruits=["Apple","Apple","Banana","Cherry","Banana","Apple"]
# c=Counter(fruits)
# print(c)
# #most_Common() it will display most common element
# print(c.most_common(1))
# print(c.most_common(2))
# print(list(c.elements()))
# #displaying no of words count in a sentence
# str="i am Tharak"
# count=Counter(str.split(" "))
# print(count)

# c1=Counter(a=5,b=3,c=2)
# c2=Counter(a=3,b=2,c=4)
# c1.subtract(c2)
# print(c1)
# print(c2)

# L1=[[1,2,3],[4,5,6],[7,8,9]]
# print(L1[0])
# print(L1[0:2])
# print(L1[0][0:])

# l=[[[1,2],[3,4]],[[5,6],[7,8]]]
# # print(l[0][0][0])
# # print(l[1][1][0])
# for i in l:
#     for j in i:
#         for k in j:
#             print(k)


# from collections import OrderedDict
# data=OrderedDict()
# data['name']='Tharak'
# data['age']='22'
# data['city']='tirupathi'
# # print(data)
# d1=OrderedDict()
# d1['a']=1
# d1['b']=2
# d2=OrderedDict()
# d2['b']=2
# d2['a']=1
# print((d1))
# print((d2))
# print(d1==d2)

#reordering
#method-move_to_end
# d=OrderedDict.fromkeys('abcde')
# print(d)
# print(d.keys())
# d.move_to_end('b')
# print(d.keys())
# print(d)

#insert and Display  in order:
# d1=OrderedDict()
# d1["Name"]="Nani"
# d1["subject"]="Python"
# d1["marks"]=89
# print(d1.items())
# for k,v in d1.items():
#     print(k,v)
# d1.move_to_end("Name")
# print(d1.items())
# for k,v in d1.items():
#     print(k,v)

#Move to start
# D1=OrderedDict()
# D1["Name"]="Tharak"
# D1["Marks"]=69
# D1["Subject"]="Python"
# D1.move_to_end("Subject",last=False)
# for k,v in D1.items():
#     print(k,v)

# d1={"Name":"Tharak", "Age":21, "S1":100 ,"Name":"Venkateswar"}
# print(d1)

#Sorting Dictonary elements
# d1={"Banana":4,"Cherry":3,"Apple":1,"Ape":3,"Aa":1}
# print(d1)
# sorted_d1=OrderedDict(sorted(d1.items()))
# print(sorted_d1)

#Default Dict 
# Automatically provides a default value for missing keys so you dont get KeyError
#Example1:Avoiding KeyError
# from collections import defaultdict
# marks=defaultdict(int) #Default value=0
# marks["Tharak"]+=10
# marks["Kiran"]+=20
# marks["Nani"]
# print(marks)
# marks=defaultdict(list)
# marks['Nams'].append("Nani")
# marks['Nams'].append("Ramesh")
# marks['Nams'].append("Suresh")
# marks['suubject']="Maths"
# print(marks)

#Defaultdict with List for Grouping
# Group=defaultdict(list)
# data=[("A",10),("B",20),("A",15),("B",5)]
# for k,v in data:
#     Group[k].append(v)
# print(Group)

#Counting words manually
# text="apple apple banana apple"
# Count=defaultdict(int)
# for word in text.split():
#     Count[word]+=1
# print(Count)

#defaultDict with lambda default
# person=defaultdict(lambda:"Not Found")
# person['name']='Ramesh'
# print(person['name'])
# print(person['marks'])#Not Found
# print(person['location'])#Not Found

#nested defaultdict (2D Dictionary)
# marks=defaultdict(lambda:defaultdict(int))
# marks["Ravi"]["Marks"]=85
# marks["Ravi"]["Python"]=90
# marks["Tharak"]["Stats"]=97
# print(marks)


#meta classes
#meta classes are classes for classes
#just like objects are created from classes 
#classes are created from metaclasses
#BY default ,Python uses type as the metaclass for all classes
#They allow you to control class creation -Modifying class attributes,methods ,validations,etcc


#Basic Idea
# object<--Class<--Metaclass
#When we define a class using class,Python uses a metaclass to createit

# Why use Meta class
#Automatically Modify classes
#Enforce certain rules on the class creation
#Register classes automatically
#Debug or track class creation
#Auto-Add common methods /attributes to classes

#Simple Metaclass to print Class Creation
# class MyMeta(type):
#     def __new__(cls,Name,bases,attrs):
#         print(f"Creating class:{Name}")
#         return super().__new__(cls,Name,bases,attrs)
# class Test(metaclass=MyMeta):
#     x=10
# t=Test()
# print(t.x)

#Adding extra method automatically
# class AutoAddMethod(type):
#     def __new__(cls,Name,bases,attrs):
#         attrs['say_hello']=lambda self:"Hello from " +Name
#         return super().__new__(cls,Name,bases,attrs)
# class person(metaclass=AutoAddMethod):
#     pass
# P=person()
# print(P.say_hello())

#Class Decorators
#Aclass decorator is a function that takes a class as input and rreturns a modified class
#similar to function decorators ,but they work on classes instead of functions
#They help in adding extra behaviour to classes without modifying the original class code

# #Basic Syntax
# def add_method(cls):
#     def greet(self):
#         return "Hello from "+ self.__class__.__name__
#     cls.greet=greet
#     return cls
# @add_method
# class Person:
#     pass
# P=Person()
# print(P.greet())

#Counting Objects Created
# def instance_counter(cls):
#     cls.count=0
#     original_init=cls.__init__
#     def new_init(self,*args,**kwargs):
#         cls.count+=1
#         original_init(self,*args,**kwargs)
#     cls.__init__=new_init
#     return cls
# @instance_counter
# class Student:
#     def __init__(self,Name):
#         self.Name=Name
# s1=Student("Ravi")

#Singleton Design Pattern
#A Single pattern ensures that :
#Only one object (instance) of a class exists through out the program
#Any further object creation returns the same instance.
#Used in:
#Database connection
#Logging
#Configuration settings
#External resource managers

#Example1:Classic Singleton Using __new__
# class Singleton:
#     _instance=None

#     def __new__(cls):
#         if cls._instance is None:
#             cls._instance=super().__new__(cls)
#         return cls._instance
# #Testing 
# s1=Singleton()
# s2=Singleton()
# print(s1 is s2)

# class Borg:
#     _shared_State={}
#     def __init__(self):
#         self._dict_=self._shared_state
# a=Borg()
# b=Borg()
# a.x=10
# print(b.x)

# Factory Pattern 

# Factory pattern is a credential design pattern that :
# -provides a way to create objects without exposing
# -object creation logic to the client
# -The client only uses a common interface  but factory decides which class to instance.

# Used in large applications 
# Helps achieve loose coupling
# Better <Maintainability

# class Dog:
#     def speak(self):
#         print("Bow Bow")
# class Cat:
#     def speak(self):
#         print("Meow")
# class AnimalFactory:
#     @staticmethod
#     def get_animal(animal_type):
#         if animal_type=="Dog":
#             return Dog()
        
#         elif animal_type=="Cat":
#             return Cat()
#         else:
#             raise ValueError("UNKNOWN ANIMAL TYPE")
# af=AnimalFactory.get_animal("Dog1       ")
# af.speak()

# str="Durga Ramesh"
# # str.split()
# print(str[::2])
# print(str[:1:-2])

# l=list(map(int,input("enter elements:").split(",")))
# print(l)
# Sorted_l=sorted(l)
# print(Sorted_l)
# if l==Sorted_l:
#     print("Sorted")
# else:
#     print("Not sorted")

# avg=sum(l)/len(l)
# convert to upper
# List=list(map(str,input("enter String:").split()))
# Upper=[]
# for i in List:

#     Upper.append(i.upper())
# print(Upper)
# print(Upper)
str=input("enter")
