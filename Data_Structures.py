# #Type if  data structure 
# # 1.List 
# # 2.Tupll
# # 3.Set
# # 4.Dictionary

# """ List :-"""
# # Ordered nature(You can access any element at any point of time)
# a=[12,45,67,456,56,67]
# print(a)
# print(type(a))
# print(a[-1])    #67

# #Muutable nature (You can change any value on your list)
# l=[10,30,40,50,60]
# l[0]=20
# print(l)

# #We can anything inside list
# l=[1,13,45.3,True,"Hello"]

# #It can store duplicate 
# t=[1,2,3,4,5,4,5,6,6,7,9]

# #traversing on list (use loop)
# ls=[10,30,40,50,60]
# #traversing on values
# for i in a:
#     print(i)
# #riversing on index
# for i in range(0,len(a)):
#     print(f"{i} : {a[i]}")

# lst =[10,20,30,40,50,60,70,80,90]
# lst.append(60)  #add element at end of the list
# lst.insert(2,90) #it will add the elelment 90 at the 2nd position of list
# n =lst.pop(4) #it will remove 4th index element and this element will store in n
# n =lst.pop() #it will remove last element from list
# lst.remove(60) #it will remove 60
# lst.clear() #clear all elements
# lst.sort() #it will arrange elements in increasing order
# lst.sort(reverse=True) #it will arrange elements in decresing order
# print(lst)


"""Q1. Print all positive and negative elements separately"""
# l=[3,-1,4,-5,9]
# positive=[]
# negative=[]
# for i in range(0,len(l)):
#     if l[i]>=0:
#         positive.append(l[i])
#     elif l[i]<0:
#         negative.append(l[i])
# print(f"Positive : {positive}")
# print(f"Negative : {negative}")

"""Q2. Find the mean (average) of all list elements."""
# l=[10,20,30,40]
# sum=0
# for i in range(0,len(l)):
#     sum+=l[i]
# avg=sum/len(l)
# print(f"Mean = {avg}")

"""Q3. Find the greatest element and print its index"""
# l=[4,8,2,9,1]
# gr=l[0]
# id=0
# for i in range(0,len(l)):
#     if l[i]>gr:
#         gr=l[i]
#         id=i
# print(f"Greatest = {gr} at index {id}")

"""Q4. Find the second greatest element"""
# l=[4,8,2,9,1]
# g=l[0]
# sg=l[1]
# for i in range(0,len(l)):
#     if l[i]>g:
#         sg=g
#         g=l[i]
# print(f"Second greatest = {sg}")

# """Q5.Check if the list is already sorted """
# l=[1,3,5,7,67,19,7]
# for i in range(0,len(l)-1):
#     if l[i]>l[i+1]:
#         print("List is not sorted ! ")
#         break
# else:
#     print("List is sorted !")