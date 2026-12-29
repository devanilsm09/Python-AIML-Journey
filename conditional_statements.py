"""You have to take input of age and tell the person cna vote or not"""

# age=int(input("Enter your age : "))
# if age>18 :
#     print("Yes ! This person can vote.")
# else:
#     print("You can not vote.")

"""Q1.Accept two numbers and print the greatest between them """
# while(True):
#     num1=int(input("Enter first number : "))
#     num2=int(input("Eneter second number : "))
#     if num1>num2:
#         print(f"{num1} is greater.\n")
#     elif num1<num2:
#         print(f"{num2} is greater.\n")
#     else: 
#         print(f"Both numbers are equal.\n")

"""Q2. Accept gender from user and print a greeting messige."""
# gen = input("Enter your gender : ")
# if gen =='M' or gen =='m':
#     print("Good Morning Sir ")
# elif gen =='F' or gen =='f':
#     print("Good Morning Ma'am ")
# else: 
#     print ("Invalid gender")

"""Q3. Accept an integer and check if it is even or odd."""
# n=int(input("Enter a number : "))
# if n%2==0:
#     print("Given number is even.")
# else:
#     print ("Given number is odd.")

"""Q3. Accept name and age check if the user is a valid vpter(18+)."""
# nm=input("Enter your name : ")
# age=int(input("Enter your age : "))
# if age>=18:
#     print(f"Hello {nm},you are a valid voter.")
# elif age<18:
#     print(f"Hello {nm},you are not valid voter.")

"""Q4. Accept a year and check if it is a leap year."""
y=int (input("Enter year : "))
if (y%100 !=0 and y%4==0) or (y%400==0):
    print (f"Yes, {y} is leap year .")
else:
    print (f"{y} is not leap year.")