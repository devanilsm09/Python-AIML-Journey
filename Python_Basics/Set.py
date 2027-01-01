# #Set can store only unique elements in it
# l=[1,2,3,43,5,5,3,3,4,5,6,5,4,3,21,2,4,5,6,7,7,8,89,7,7,65,5,4,3]
# unique_elements=set(l)
# print(unique_elements)

# #Set elements have their own unique hash value 
# s= "hello"
# print(hash(s)) #It will print hsh value of "hello"

# set={1,"hello",(1,2,3)} 
# """We can store all things those are immutable in the set (we cant stor list in set)"""

# s={10,20,30,40} #We can not access the elements of set like list 

# #but we can use loop in set with different way
# s={10,20,30,40,50,60}
# for i in s:
#     print(i) # It will print set elements randomly

#Different Methods in set
# s={10,20,30}
#s.add(40) #4 will added in set anywhere not only at last
#s.clear() #it will clear all the elements in set(it is also a best method for create empty set)
#s.discard(30) #30 will remove from set
# a=s.pop() #it will remove any one element from set and store in a
# print(a)
# print(s)

