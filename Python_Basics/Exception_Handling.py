# a="10"
# b =5
# print(a+b)  #It will show type error

# a=int(input("Enter a 1st number : "))
# b=int(input("Enter a 2nd number : "))
# print(a/b) #In case b=0 it will show error  and code will stope here 

# try:#After using this it will not show error even b=0
#     print(a/b) 
# except Exception as err: #After using this it will not show error even b=0
#     print(f"Sorry an error occured as {err}")
# else: #It will execute when except will not execute 
#     print ("No errors occured ") 
# finally: #It will execute even whatever error
#     print("If there are errors or there are no errors I will run no matter what")
# name=input("Enter your name : ")
# print(f"Your name is  {name}")

age =int(input("Enter your age : "))
if age<18:
    raise TypeError("You are not eligible")

print("You are elegible")