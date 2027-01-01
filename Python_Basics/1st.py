# a= 'A'
# b=' '
# print(ord(a))  #it will ptint ascii value
# print(ord(b))  #it will ptint ascii value

# asm="Hello"
# print(asm[1],asm[-3])

#string slicing
c='COLLEGE'
print(c[1:5:1])  #it will print 'OLLE' [start : stop : step]
print(c[1:5:2])  #it will print 'OL'
print(c[0:8:2])
print(c[::2])

print("\n")
a="Hello how are you"
print(a[6:9:1]) 
print(a[14:17:1]) 
print(a[:5:1]) 
print("\n")
#type conversion
a="12"
b=int(a)
print(type(a))
print(type(b))
print("\n")

n="12.5"
# m=int(n) #it will not convert
o=float(n) #it will convert
# print(m) 
print(o) 

