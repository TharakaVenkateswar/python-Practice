# ...

#     control flow statements
#    By using these statements we can create a block of code with in a program
#    to implement some logic and can able to control the flow of execution of a program
#                        Control flow statements were three parts 
#                              |
#      | ----------------------|-------------------------------------|
#      |                       |                                     | 
# conditional             Looping or                               jumping  
# statements              iterative statements                    statements
#    |                         |                                      |
# if                          while                                  break    
# if else                     do-while                               continue
# if else ladder              for loop                               pass
#         (nested)
# switch  

# condition statements are which used to perform some evaluation and controls the output.
# looping statements or iterative stmts are used to implement some iterations on evaluation of a block in a program.
# jumping statemnts these are the statements used to break a logic or skip the execution of a block in a program.

'''
# # #if condition and else
jhon =79
kamal=75
if(jhon>kamal):
        print("kamal got highest marks")
else:
        print("jhon got highest")}
       #else if ladder
t=89
u=90
j=10
#note:from above marks validation program it will work onlyfor some instances but using this if elif else we might 
#get invalid response due to some logicall implementation errors
# ex:t=89 u=90 j=100
#lets consider values of t u j as follows here 98>90 so we declare t>u as output by neglecting j
#but actually j is the greatest among 3 then we need to correct our logic.

if(t>u) :
        print("t is greter than u" )
elif(u>j):
        print("u is greater than j")
else:
        print("j is greater than u and t")}      

#if-elif -else implemented with logical operator [greatest among three numbers unsing else if ladder]

t=89
u=90 
j=100
if((t>u) and (t>j) ) :
        print("t is greter than u and j" )
elif((u>j) and (u>t)):
        print("u is greater than j and t")
else:
        print("j is greater than u and t") }

x=y=z=90
print(x,y,z)
d,f,t=90,45,100
print(d,f,t)
result=d if( d>f and d>t) else(f if f>t and f>d else t)
print(f"my result of greatest :{result}")

 #single line for ans aggregate 

print(max(12,4,5))
print(min(34,56,1))
#dynamic input
num=90
print(f" type of {num} is {type(num)}")
num1=input("\n enter first number:")#if not given data type it take as str as data type12
num2=input("\n enter second number:")
print(f" type of {num1} is {type(num1)}")
print(f" type of {num2} is {type(num2)}")
#input taking
num1=int(input("\n enter first number:"))
num2=int(input("\n enter second number:"))
print(f" type of {num1} is {type(num1)}")
print(f" type of {num2} is {type(num2)}")
print(sum([num1,num2]))

#aggregate fun for count is length built in fns sum min max lenght

#note:when we declare any identifier the name of that variable or array or any block name should not be a key word 
#and any function name and the name of this identifier should be unique.in some times variables are also known as fields

num1=132
num2=90
print(len([num1,num2]))
print(sum([num1,num2]))
add=sum([num1,num2])
count=len([num1,num2])
print(f"average of num1 and num2: {add/count}")


#switch case
def greet():# defining a fn to print a msg with print stmnt
    print("good noon")
greet() # calling a function which automatically prints msg
'''

#switch -(if-elif-else)
'''
choice=int(input("\n enter your choice:"))
def switch_case(choice):
    if choice==1:
        print("option-1")
    elif choice==2:
        print("option-2")
    elif choice==3:
        print("option-3")
    elif choice==4:
        print("option-4")
    else:
        print("invalid choice or timeout")

switch_case(choice)
'''
'''
print("\n\t welcome to quiz!!!\n")
print("\n Q1.where is tajMahal located?")
print("\n options \n 1.faridhabad \n 2.agra \n 3.ap \n 4.delhi")
answer=int(input("\n enter your choice:"))
def quiz(answer):
    if answer==1:
        print("\n wrong👎")
    elif answer==2:
       print("\n right👍")
    elif answer==3:
        print("\n wrong👎")
    elif answer==4:
         print("\n wrong👎")
    else:
        print("invalid option")
quiz(answer)'
'''
'''
#prime number
num=int(input("enter the value:"))
if(num==1 or num==0):
    print("\0 and 1 are not prime numbers")'
    '''''
#looping - while do-while for
'''1.entry control loop
these are the loops which consider entry points of a loop ex:while,do-while
while:-it is an entry control loop which iterates till the condition is true. 
->this while loop  might be caught in an abormal state called infinity loop when certain condition was always true.
ex:-i=0
while(i<10):
   print(i)

   this simple while loop having a chance of caught in infinity loop to avoid that we need to use break statement or defined loop ranges.
   ex:-
   i=int(input("\n enter start:"))
   n=int(input("\n enter lst:"))
   while(i<=n):
   print(i)
   i=i+1
   ex:-i=int(input("\n enter start:"))
   n=int(input("\n enter lst:"))
   while(i<=n):
   print(i)
   i+1(for here it will be infinity)
   break(this statement exits the loop )
do-while:-
n=1
while True:
print(n)
n+=1
if n>30:
break
2.exit control loop
for:-
for i in range(12,17)
    print(i)
    for even num
    for i in range(1,100):
    if(i%2==0):
    print(i)
    else:
    continue

        for i in range(1,100,2)(for odd)
        for i in range(1,100,2)(for even)
        print(i+1)
def:-for loop is a exit and entry control loop which executes per defined range 
syntax:-for i in range(start,end,step)
           block execution
           start=starting point of the loop
           end=its an exit point of the loop
           step=it is the instancing point of the loop
           if (step=1) the iterations will be as normal
           if (step=-1) the iterations will be iin reverse
           if (step=n) the iterations will be skip according to n.
'''
'''for i in range(10,20):
    if i==15:
        continue#skips one block of statement stop printing 15 (it skips one statement)
    print(i)'
    '''
res=0
for i in range(2,20):
    result=result+i
print(result)    