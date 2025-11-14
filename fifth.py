print(reversed("tharak"))
print(numrev(925))
n=int(input("\n enter number:"))
# def numrev(n):

#     return n
def numrev(n):
    rev=0
    num=n
    # num=int(input("enter number:"))
    if num<0:
        print("number should be greater then 0")
    else:
        while(num>0):
            rem=num%10
            rev=rev*10+rem
            num//=10
    print(f"my rev:{rev}")
# def pal(x):
#         reverse=numrev(x)
#         print(f"my reverse number is {x}:{reverse}")
#         if reverse==x:
#             print("its palindrome")
#         else:
#             print("its not palindrome")
# def fact(q):
#      for i in range(q,1,-1):
#         #print(i)
#         f=f*i
#         return f
# ssince we are having cast librry support so python program can implement many type of functionaliyies like array operations with num printfile operations with fs and regular expressions wu=ith rigx
# data sets and data analytics will be handled with numpile pandas mat plot lip
# pi spark seaborn keras
     #fibonacci series 
     #0,1,1,2,3,5,8,13,21,34,55,89..........
# def fibo(r):
#     a,b=0,1
#     lists=[]
#     for _ in range(r):
#         a,b=b,a+b
#         lists.append(a)
#         return list
#file handling
#with python we can handle file system or file explorer and their operations based on our os  module
# the basic operations on files with my file system 
# 1)create-creating a file 
# 2)write,read,update and delete 
'''
data is a piece of information which can be stored and manipulated
file:-it is a format in os which is used to manage the data and operations
folder or directory :-its a collection in os used to manage the files and memory and operations
this folder also involves in thread and process synchronization of file which connected with different tasks
path:a path is a location of the file or a directory which helps us to locate and perform some operations
types of path:
1)absolute path   2)relative path 
ex:-absolute:d:\tharakassignment\python.py
relative:
file extensions are which indicates the type of the file along with file name
ex:-.py ,.c,.java,.cs,.cpp,.js,.ejs,....
normal files:.txt,.xls,.csp,.pdf,.ppt,
here  we may have classified the files in different categories
1)assembly files or registers and libraries(.asm)
2)operational or executional files(source files,.exe,.msi )
3)encryption files (.zip ,.rar)
File modes in  python----------------
read -'r' -default read mode
'w'-write-open---> write--> create -->truncate
'a'- append-->open-->write-->create 
'x'-exclusive creation-->open
'b'--> binary 
't'->text mode'''
myfile=open("data.txt","r")
content=myfile.read()
print(f"my data:\n{content}")
myfile.seek(0)
line=myfile.readline()
print(f"my line dt:{line}")
lines=myfile.readlines()
print(f"\n lines dt:{lines}")
myfile_write=open("data.txt","w")
myfile_write=write("uwtfdtuegvciybgcfcnj","w")
lines=myfile.readlines()
print(f" \n lines after write dt:{lines}")
#accessing file
