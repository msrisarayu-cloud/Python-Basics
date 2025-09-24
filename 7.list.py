list1 =[10,20,30,40,50]
list2 =[10.1,20.2,30.3,40.4,50.5]
list3 =[True,False,True,True]
list4 =[10,20.5,"hello",True,"False"]
print(list4)
list1 = [10,20,30,40,50]
print(list1[2])
print(list1[-4])
print(list1[-1])
list2 = ["10","20","30","40","50"]
print(list2[2:-2])
slc1 = ["Prabhas","Balayya","PSPK","BOB","Bhai"]
print(slc1[0:3])
print(slc1[2:4])
print(slc1[-4:])
kalkicast = ["Prabhas","kamal h","SSR","Deepika","Amita b"]
kalkicast.append("Disha patani")
print(kalkicast)
kalkicast.insert(2,"Vijay")
print(kalkicast)
kalkicast.extend(["Anudeep","Mrunal","Bujji","Vijay"])
print(kalkicast)
kalkicast.insert(5,"Brahmanadam")
print(kalkicast)
kalkicast.remove("Vijay")
print(kalkicast)
kalkicast.pop(6)
print(kalkicast)
kalkicast[1] = "Sandeep Reddy V"
print(kalkicast)
a=[1,2]
b=[3,4]
c=a+b
print(c)
a=[1,2]
n=int(input("Enter the n value:"))
b=a*n
print(b)
a=[2,4,6,8,10,12,14]
print(a.index(12))
print(a.count(8))
cnt = 0
print(a.count(8))
for i in range(10):
    if i==8:
        cnt = cnt+1
        print(cnt)
st = [25,12,5,31,13,18,7,45,8,55,68]
st.sort()
print(st)
st.reverse()
print(st)
st1 = [25,8,4,7,10]
st1.sort(reverse=True)
print(st1)
frnd1 = ["A","C","D","A","D","B","B","C","C","A","A"]
frnd2 = frnd1.copy()
print(frnd2)
frnd2[3]="B"
print(frnd2)
st = [25,12,5,31,13,18,7,45,8,55,68]
print(len(st))
print(max(st))
print(min(st))
print(sum(st))
cars = ["thar","jaguer","Audi","BMW"]
for car in cars:
    print("cars=",car)
list1 = []
n = int(input("Enter the number of list values:"))
for i in range(0,n):
    a=input("Enter the list values:")
    list1.append(a)
print(list1)
list2 = []
for x in range(0,11):
    list2.append(x)
print(list2)
list3 = [10,20,30,40,50]
sum=1
for i in list3:
    sum = sum*i
print(sum)
list = ["y","t","h","o","n"]
sum = "P"
for i in list:
    sum = sum+i
print(sum)
list = [7,18,12,31,45,17,10,23,229,227]
max = list[0]
min = list[0]
for num in list:
    if num>max:
        max = num
    if num<min:
        min = num
print(max)
print(min)
list1=["Ramesh","Suresh","Ravi"]
Searching_name = input("Enter the name to be found:")
found = False
for i in list1:
    if Searching_name==i:
        found = True
if found:
    print("Yes")
else:
    print("No")
Numbers=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]
even_count = 0
odd_count = 0
for i in Numbers:
    if i%2==0:
        even_count+=1
    else:
        odd_count+=1
print("Number of even count:",even_count)
print("Number of odd count:",odd_count)
a=[-3,-2,-1,0,1,2,3]
list = []
for i in range(len(a)):
    if a[i]>=0:
        list.append(a[i])
print(list)
b=[2,6,12,20]
m=int(input("Enter the numbers to be multiplied:"))
list=[]
for i in  b:
    list.append(i*m)
print(list)
m=[-2,6,9,-5,45,96,-30]
pos=0
neg=0
for n in m:
    if n>0:
        pos+=1
    elif n<0:
        neg+=1
print("Number of positive count:",pos)
print("Number of negative count: ",neg)
list=["12","30","45","30","50"]
list.remove("30")
print(list)






