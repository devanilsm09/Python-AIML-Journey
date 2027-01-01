"""Number guissing game - computer picks a random nmumber ,user keeps gussing until correct."""

# import random
# com =random.randint(1,100)
# tries=0
# while True:
#     tries+=1
#     hum=int(input("Guess the number between 1 - 100 : "))
#     if com==hum:
#         print(f"Congratularion🎉 you have won in {tries} tries !")
#         break
#     elif hum>com:
#         print("Sorry ! wrong guess,go lower⏬")
#     elif hum<com:
#         print("Sorry ! wrong huess, go highr⏫")

# import random
# chices=["stone","paper","scissor"]


"""Stone, Paper, Scissors Game using Python"""

# import random
# options=["stone","paper","scissors"]
# user_score=0
# computer_score=0
# while True: 
#     com=random.choice(options)
#     user=input("\nEnter stone,paper or scissors : ").lower().strip()
#     if user not in options:
#         print("Invalid choice! Try again.")
#         continue
#     print (f"Your choice : {user}")
#     print(f"Computer's choice : {com}")
#     if com==user:
#         print("It's a draw! ")
#     elif (user=="stone" and com =="scissors") or (user=="paper" and com =="stone") or (user=="scissors" and com =="paper"):
#         print("Congratulations you win !")
#         user_score+=1
#     else:
#         print ("Computer wins !")
#         computer_score+=1
#     play_again=input("\n Do you want to play again : ").strip().lower()
#     if play_again !="yes":
#         print(f"Computer's score : {computer_score}")
#         print(f"Your score : {user_score}")
#         print("\n\tThank you for playing !")
#         break

""" File Handling System """
from pathlib import Path
import os

def createfile():
    try:
        fname=input("Enter your file name : ")
        path=Path(fname)
        if not path.exists():
            with open (path ,"w") as fs:
                data=input("Write data that you want to store in your file : ")
                fs.write(data)
            print("File creating successfully.")
        else:
            print("Error ! File name already exists.")
    except Exception as err:
        print(f"An error occured as {err}")
def readfile():
    try:
        name=input("Enter your file name : ")
        path=Path(name)
        if path.exists():
            with open (path,"r") as fs:
                content=fs.read()
                print(f"Your file content is : \n{content}")
        else:
            print("Error! No such file exist.")
    except Exception as err:
        print(f"An error occured as {err}")
def updatefile():
    try:
        name=input("Enter your file name : ")
        path =Path(name)
        if path.exists():
            print("1. Renaming the file")
            print("2. Appending the content")
            print("3. Overwriting the file")
            choice=int(input("Enter your choice : "))
            if choice==1:
                newname=input("Tell your new file name : ")
                new_path=Path(newname)
                if not new_path.exists():
                    path.rename(new_path)
                    print("Renamed successfully. ")
                else:
                    print("File already exists !")
            elif choice==2:
                with open(path,'a') as fs:
                    data =input("What do you want to append : ")
                    fs.write("\n"+data)
                print("Sucessfully appended.")
            elif choice==3:
                with open(path,"w") as fs:
                    data=input("Enter the data that you want to overwrite in your file : ")
                    fs.write(data)
                    print("Overwrite sucessfully.")
        else: 
            print("Error! No such file exist.")
    except Exception as err:
        print(f"An error occured as {err} ")
def deletefile():
    try:
        name=input("Enter your file name : ")
        path=Path(name)
        if path.exists():
            path.unlink()
            print("File deleted successfully.")
        else:
            print("Error ! No such file exists.")
    except Exception as err:
        print(f"An error occured as {err} ")
while True :
    print("Press 1 for creating a file.")
    print("Press 2 for reading a file.")
    print("Press 3 for updating a file.")
    print("Press 4 for deleting a file.")
    print("Press 5 for exit.")

    a=int(input("\nEnter your choice according to opration you want to do : "))
    if a==1:
        createfile()
    elif a==2:
        readfile()
    elif a==3:
        updatefile()
    elif a==4:
        deletefile()
    elif a==5:
        print("Thank you !")
        break
    else: 
        print("Invalid choice.")