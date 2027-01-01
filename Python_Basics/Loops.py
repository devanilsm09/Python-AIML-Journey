
# n=int (input("Enter a number : "))
# for i in range(1,11,1):
#     print(f"{n} X {i} = {i*n}")


# n=int (input("Enter a number : "))
# for i in range(n,(n*10)+1,n):
#     print(i)


# s="Students"
# for i in range(0,len(s),1):
#     print(f"{i} : {s[i]}")


# s="Students"
# for i in s:
#     print(i)

"""Q1. Print "Hello World" n times."""
# n=int (input("Enter a number : "))
# for i in range(n):
#     print("Hello World")

"""Q2. Print natural number from 1 to n."""
# n=int(input("Enter a number : "))
# for i in range(1,n+1,1):
#     print(i)

"""Q3. Reverse for loop print ndown to 1"""
# n=int(input("Enter a number :"))
# for i in range(n,0,-1):
#     print(i)

"""Q4. Print the multiplication table of a number """
# n=int (input("Enter a number : "))
# for i in range(1,11,1):
#     print(f"{n} X {i} = {n*i}")

"""Q5. Print the sum of first n natural numbers """
# n=int(input("Enter a number : "))
# sum=0
# for i in range(1,n+1,1):
#     sum+=i
# print(sum)

"""Q6. Print the factorial of number n """
# n=int (input("Enteter an number : "))
# fac=1
# for i in range ( 1,n+1,1):
#     fac*=i
# print(fac)

"""Q7. Print sum of  all even and odd numbers in a rnage separately"""
# n1=int(input("Enter starting of range : "))
# n2=int(input("Enter ending of range : "))
# es=0
# os=0
# for i in range(n1,n2+1,1):
#     if i%2!=0:
#         os+=i
#     elif i%2==0:
#         es+=i
# print(f"Even sum = {es}")
# print(f"Odd sum = {os}")

"""Q8. Print all factors of a number """
# n=int(input("Enter a number : "))
# for i in range(1,n+1,1):
#     if n%i==0:
#         print(i)

"""Q9. Check if a number is perfect(sum of factor=the number itself)"""
# n=int(input("Enter a number : "))
# sum =0
# for i in range(1,n,1):
#     if n%i==0:
#         sum+=i
# if sum ==n:
#     print(f"{n} is a Perfect Number✅")
# else:
#     print(f"{n} is not a Perfect Number")

"""Q10. Check if a number is prime."""
# n=int(input("Enter a number : "))
# isPrime=True
# if n<=1:
#     isPrime=False
# for i in range(2,n,1):
#     if n%i==0:
#         isPrime=False
# if isPrime==True:
#     print(f"{n} is prime.")
# elif isPrime==False:
#     print(f"{n} is not prime.")

"""Q11. Reverse a string without using built in function"""
# str=input("Enter a word : ")
# rev=""
# for i in range(len(str)-1,-1,-1):
#     rev+=str[i]
# print(rev)

"""Q12. Check if a string is palindrom."""
# s=input("Enter a word : ")
# rev =""
# for i in range(len(s)-1,-1,-1):
#     rev+=s[i]
# if s==rev:
#     print("Palindrom")
# else :
#     print("Not palindrom")

"""Q13. Separate each digit o f a number and print on a new line."""
# n=int(input("Enter a number : "))
# while n>0:
#     ld =n%10
#     print(ld)
#     n//=10

"""Q14. Accept a number and print its reverse."""
# n=int(input("Enter a number : "))
# rev=0
# while n>0:
#     ld =n%10
#     rev*=10
#     rev+=ld
#     n//=10
# print(rev)

"""Q15. Check if the number is palindromic"""
# n=int(input("Enter a number : "))
# ori=n
# rev=0
# while n>0:
#     ld=n%10
#     rev*=10
#     rev+=ld
#     n//=10
# if(ori==rev):
#     print("Palindrome ✅")
# else:
#     print("Not palindrome❌")
