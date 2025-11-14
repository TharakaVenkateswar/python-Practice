'''try:
    num=int(input("\n enter num:"))
    print(num/0)
except ZeroDivisionError:
    print("i got some issue")
finally:
    print("execution completed")'''
# try:
#     file=open("data.txt","w")
#     content=file.read()
#     print(f"\n my data {content}\n")
#     file.write("\n\n ioppppu")
# except FileExistsError:
#     print(" the file is missing...")
# except PermissionError:
#     print("the file is missing...")
# else:
#     result=file.open("sample.txt","r")
#     result=file.read()
#     print("\n my data \n:",result)
# finally:
#     file.close()
#     print("file system closed..")
# class ageerror(exception):
#     pass
# try:
#         age=int(input("enter age:"))
#         if age <18:
#             raise ageerror("\n u r not eligiblle ..!")
#         else:
#             raise ageerror("\n u r eligible..!")
# except ageerror as e:
# #         print(e) 
# class greet:
#     def __init__(self,name):
#         self.name=name

#     def morning():
#         print(f"good morning ")
#     def noon():
#         print("good noon")
#     def eve():
#         print("its clear dusky")
#     def night():
#         print("good night")
# pname=input("\n enter your name:")
# person1=greet(pname)
# # person1=greet.morning()
# def displayinfo(self):
#     print(f"\n hello welcome,"{self.name})
#     print(f"\n age:"{self.age})
#     print(f"\n PIN:"{self.acpin})
def login():
    i=3
    while(i>0):
        print("\n \t\t welcome to login")
        logname=input("\n enter name:")