"""Create file"""
# open("Hello.txt","x") #It will only creat a new file("x" is used to creat a file)

"""Write something in file"""
# file=open("Learning_python.txt","w")#use "w" whene we want to write somthing inside file
# data=input("What you want to write in your file ?")
# file.write(data)

"""Reading File"""
# file=open("Mini_Projects_Using_Python.py","r") #Use "r" when we want to read the data in the particular file
# print(file.read())

"""Update file"""
# open("File_name.txt","x")  #Create new file

# file=open("File_name.txt","w") #write something inside file
# data=input("Enter things that you want to write in file :")
# file.write(data) # write is a function useed to write something in file

# """Read file"""
# file=open("File_name.txt","r")
# print(file.read())

file=open("File_name.txt","a") #This is actually used for update file
print(file.write(" my name is anil"))

with open("File_name.txt","a") as f:
    f.write("\ni want to check if it is working or not")