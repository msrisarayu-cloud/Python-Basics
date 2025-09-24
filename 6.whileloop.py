i=0
while i<10:
    print(i)
    i+=1
i=9
while i<=27:
    print(i)
    i+=1
i=0
while i<=20:
    print(i)
    i+=2
i=0
while i<=6:
    print(i**2)
    i+=1
i=1
while i<=10:
    print("5 x",i,"=",5*i)
    i+=1
sum=0
i=1
while i<26:
    sum=sum+i
    i+=1
    print(sum)
sum=1
i=1
while i<26:
    sum=sum*i
    i+=1
    print(sum)
sum=0
for i in range(1,26):
    sum=sum+i
    print(sum)
sum=1
for i in range(1,26):
    sum=sum*i
    print(sum)
for i in range(1,10):
    if i==6:
        continue
    else:
        print(i)
for i in range(10,6,-1):
    if i==0:
        continue
    else:
        print(i)
    

    