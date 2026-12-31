""" Dictionary :-"""

# d={10:100,20:200,30:300,40:400,50:500}
# #Different methods in dictonary
# d.clear() #clear all elements
# d.get(10) #It will give output 100
# print(d.items()) #it will create a tuple of all keys inside list
# print(d.keys()) #it will print the keys of dictionary
# print(d.values()) #it will print the values of dictionary
# print(d.pop(20)) #it will remove the value 20th kay and print it 
# print(d)
# d.popitem() #it will remove last element
# print(d) 
# d.update({10:1000})
# print(d)

# #traversing (loops)
# for i in d:
#     print(f"{i} : {d[i]}")

"""Q1. Marge two dictionaries into one."""
# d1={"a":10,"b":20,"c":30} 
# d2={"d":40,"e":50,"f":60}
# d1.update(d2)
# print(d1)
        #or
# d1={"a":10,"b":20,"c":30} 
# d2={"d":40,"e":50,"f":60}
# for i in d2:
#     d1[i]=d2[i]
# print(d1)

"""Q2. Sum all values in a dictionary"""
# d={10:100,20:200,30:300,40:400,50:500}
# sum=0
# for i in d:
#     sum+=d[i]
# print(f"Sum : {sum}")

# """Q3. Count the frequency of each element in a list using a dictionary"""
# l=['a','c','c','d','a','d','a','c','a']
# d={}
# for i in l:
#     if i in d.keys():
#         d[i]+=1
#     else:
#         d[i]=1
# print(d)

# """Q4. Combine two dicts, adding values for common keys"""
# d1 ={'a':5,'b':3}
# d2={'b':4,'c':2}
# for i in d2:
#     if i in d1.keys():
#         d1[i]=d1[i]+d2[i]
#     else:
#         d1[i]=d2[i]
# print(d1)