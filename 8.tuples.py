coordinates =("x","y")
My_tuple = (10,20,30)
print(My_tuple)
print(type(My_tuple))
a=10
print(type(a))
b=[10]
print(type(b))
c=(10,)
print(type(c))
A=(10,20,30,40)
print(A[0])
print(A[1])
print(A[-1])
print(A[-2])
print(A[1:3])
print(A[-3:-1])
print(len(A))
print(max(A))
print(min(A))
print(sum(A))
a=(1,2)
b=(3,4)
c=a+b
print(c)
a=(1,2)
n=int(input("Enter the n value:"))
b=a*n
print(b)
a=("ramesh","suresh","ravi","praveen")
Searching_name=input("Enter the name:")
found=False
for i in a:
    Searching_name==i
    found=True
    if found:
     print("Yes it is in list a")
    else:
     print("not in list")
a=(2,4,6,8,10,10)
print(a.index(8))
print(a.count(10))
for i in range(0,5):
  print("Hello!")